// Ritmo v2.0 — el planificador de guardia de Resident Assist (residentassist.app/apps/ritmo/)
// motor.js: la lógica sin pantalla · app.js: estado, Hoy, Rutinas y Enfoque · vistas.js: Semana, Guardias, Avances, Ajustes y hojas.
// app.js pinta Hoy en cuanto llega; vistas.js entra después y termina el arranque (así la primera visita se ve antes).
const $ = s => document.querySelector(s);

const RITMO_CFG = { version: '2.0', cacheName: 'ritmo-v2.0' };
const RAR = (window.RARitmo && typeof window.RARitmo.actsDelDia === 'function') ? window.RARitmo : null;
const M = window.RitmoMotor;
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
  plus: '<svg viewBox="0 0 24 24" class="ic"><path d="M12 5v14M5 12h14"/></svg>',
  right: '<svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>',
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
const mayus = s => s.charAt(0).toUpperCase() + s.slice(1);
const diasEntre = (a, b) => Math.round((parseYmd(b) - parseYmd(a)) / 86400000);
const dayTitle = ymd => {
  const diff = diasEntre(todayYmd(), ymd);
  if (diff === 0) return 'Hoy';
  if (diff === 1) return 'Mañana';
  if (diff === -1) return 'Ayer';
  return mayus(weekdayName(ymd));
};
// Los nombres van escritos aquí: pedirlos al navegador (toLocaleDateString) en cada día de la semana y del mes trababa la primera pantalla
const NOMBRES_DIA = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
const NOMBRES_MES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const weekdayName = ymd => NOMBRES_DIA[parseYmd(ymd).getDay()];
const monthName = ymd => NOMBRES_MES[Number(ymd.slice(5, 7)) - 1];
const longDate = ymd => `${Number(ymd.slice(8))} ${monthName(ymd).slice(0, 3)}`;
const fullDate = ymd => `${Number(ymd.slice(8))} de ${monthName(ymd)}`;
const cuando = ymd => { const n = diasEntre(todayYmd(), ymd); return n === 0 ? 'hoy' : n === 1 ? 'mañana' : n === -1 ? 'ayer' : n > 0 ? `en ${n} días` : `hace ${-n} días`; };
const dowLetter = ymd => ['D', 'L', 'M', 'X', 'J', 'V', 'S'][parseYmd(ymd).getDay()];
const minutesFromTime = t => { if (!t) return null; const [h, m] = t.split(':').map(Number); return h * 60 + m; };
const clockFromMinutes = min => { min = ((min % 1440) + 1440) % 1440; return `${pad(Math.floor(min / 60))}:${pad(min % 60)}`; };
const formatDuration = min => M.duracion(min);
const fmtClockSec = sec => { sec = Math.max(0, Math.ceil(sec)); return `${pad(Math.floor(sec / 60))}:${pad(sec % 60)}`; };
const minutesNow = () => { const n = new Date(); return n.getHours() * 60 + n.getMinutes(); };
const secondsNow = () => { const n = new Date(); return n.getHours() * 3600 + n.getMinutes() * 60 + n.getSeconds(); };
const uid = () => Math.random().toString(36).slice(2, 9);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// Solo enlaces a páginas de esta misma plataforma (un respaldo alterado podría traer otra cosa)
const enlaceSeguro = h => (/^(?:\.\.?\/|#)[\w/?=&.%#-]*$/i.test(String(h || '')) ? h : '');
const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');
const plural = (n, uno, varios) => `${n} ${n === 1 ? uno : varios}`;
// Repinta solo si cambió: Hoy se revisa cada 15 segundos y el lector de pantalla no debe perder su lugar.
const pintado = new WeakMap();
const pintar = (el, html) => { if (pintado.get(el) !== html) { el.innerHTML = html; pintado.set(el, html); } };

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
      dlg.removeEventListener('close', onCancelEvt);
      dlg.removeEventListener('keydown', onKeydown);
    }
    okBtn.addEventListener('click', onOk);
    $('#confirmCancelBtn').addEventListener('click', onCancel);
    dlg.addEventListener('cancel', onCancelEvt);
    dlg.addEventListener('close', onCancelEvt); // al tocar fuera
    dlg.addEventListener('keydown', onKeydown);
    dlg.showModal();
    $('#confirmCancelBtn').focus();
  });
}

// ---------- Estado (100% compatible con datos previos de Ritmo) ----------
const ESCENAS = [
  { id: 's1', emoji: '🌅', name: 'Buenos días', url: '', body: '' },
  { id: 's2', emoji: '🌙', name: 'Modo descanso', url: '', body: '' },
  { id: 's3', emoji: '📚', name: 'Modo estudio', url: '', body: '' }
];
const RUTINAS = [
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
];
let acts, scenes, templates, marks, fired, soundOn, ajustes, guardias, enfoque;
let esNuevo = false; // nunca se ha usado Ritmo en este teléfono: no se escribe nada hasta que el médico haga algo

// Lo que depende del rol o ya terminó se guarda como «x-daily», «x-weekly»…: las apps que todavía tengan en su caché el núcleo
// viejo no conocen esas reglas y así no lo enseñan, en vez de avisar todos los días. Aquí se trabaja sin la marca.
const leerActs = lista => (Array.isArray(lista) ? lista : []).filter(a => a && typeof a === 'object').map(a => ({ ...a, repeat: String(a.repeat || 'none').replace(/^x-/, ''), cat: a.cat || M.catDe(a) }));
const paraGuardar = lista => lista.map(a => (a.repeat !== 'none' && ((a.solo || []).length || a.hasta) ? { ...a, repeat: `x-${a.repeat}` } : a));

function leerEstado() {
  soltarDeshacer();
  const guardadas = store.get('acts', null);
  esNuevo = guardadas === null;
  acts = leerActs(guardadas);
  scenes = store.get('scenes', ESCENAS);
  templates = store.get('templates', RUTINAS);
  marks = store.get('marks', {});
  fired = Object.fromEntries(Object.entries(store.get('fired', {})).filter(([k]) => k.includes(todayYmd())));
  soundOn = store.get('soundOn', true);
  ajustes = { despertar: '06:00', dormir: '22:30', modoEnfoque: 'continuo', sinRol: false, ...store.get('ajustes', {}) };
  guardias = { v: 1, guardias: [], vacaciones: [], cambios: [], ...store.get('guardias', {}) };
  enfoque = store.get('enfoque', {});
}
leerEstado();

let currentDay = todayYmd();
let routineTargetDay = todayYmd();
let activeView = 'viewDay';
let selectedChartDate = null;
let editingActId = null;
let editingSceneId = null;
let pickedColor = DEFAULT_COLOR;
let hechasAbiertas = false;

// Estado FocusOverlay
let focusActId = null;
let focusDay = null;
let focusTotal = 1800;
let focusRemaining = 1800;
let focusEndAt = null;
let focusRunning = false;
let focusTimer = null;
let focusFases = [];
let focusFase = 0;
let focusContado = 0; // segundos de enfoque ya sumados a Avances

function save() {
  esNuevo = false;
  soltarDeshacer(); // hubo otro cambio: «Deshacer» ya no puede regresar solo lo suyo
  store.set('acts', paraGuardar(acts));
  store.set('scenes', scenes);
  store.set('templates', templates);
  store.set('marks', marks);
  store.set('fired', fired);
  store.set('soundOn', soundOn);
}
const guardarAjustes = () => { soltarDeshacer(); store.set('ajustes', ajustes); };
const guardarGuardias = () => store.set('guardias', guardias);

// Las hojas se cierran antes de hacer el cambio: el aviso con «Deshacer» sale sobre la pantalla, no dentro de una hoja que se va.
const alEnviar = (form, dlg, fn) => $(form).addEventListener('submit', e => { e.preventDefault(); $(dlg).close(); fn(); });

// ---------- Deshacer ----------
// Hace el cambio, lo guarda, repinta y deja 7 segundos para arrepentirse. El rol que comparten las apps solo se regresa si este
// cambio lo tocó.
function conDeshacer(msg, fn) {
  const antes = JSON.stringify({ acts, marks, templates, guardias, ajustes, scenes, enfoque }), rol = localStorage.getItem('ra_v1_rol');
  fn();
  save();
  const tocoRol = localStorage.getItem('ra_v1_rol') !== rol;
  renderActiveView();
  toast(msg, () => {
    ({ acts, marks, templates, guardias, ajustes, scenes, enfoque } = JSON.parse(antes));
    save(); guardarGuardias(); guardarAjustes(); store.set('enfoque', enfoque);
    if (tocoRol) { if (rol === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', rol); }
    renderActiveView();
    toast('Quedó como estaba');
  });
}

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

// ---------- Lógica de ocurrencias (la regla vive en core/ra-ritmo-1.0.js, para que todas las apps vean lo mismo) ----------
function occursOn(a, ymd) {
  if (RAR) return RAR.occursOn(a, ymd);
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
  if (RAR) return RAR.actsDelDia(acts, ymd);
  return acts.filter(a => occursOn(a, ymd)).sort((x, y) => {
    const xa = !!x.anytime || !x.start;
    const ya = !!y.anytime || !y.start;
    if (xa !== ya) return xa ? 1 : -1;
    return (minutesFromTime(x.start) || 0) - (minutesFromTime(y.start) || 0);
  });
}

function getGuardiaStatus(ds) {
  return RAR ? RAR.guardiaState(ds) : { status: 'libre', rol: null, nextDate: '', daysUntil: null, vacaciones: null, guardias: [] };
}
const rolModelo = () => (RAR ? RAR.rolModelo() : { guardias: [], vacaciones: [], cambios: [], fuente: '', hayRa: false, hayTyo: false });
const guardiasDe = ds => (RAR ? RAR.guardiasDe(ds) : []);
const tipoDia = ds => (RAR ? RAR.tipoDia(ds) : 'libre');
const tramosDe = ds => { const t = g => ({ ent: minutesFromTime(g.ent), dur: RAR.durGuardia(g) }); return RAR ? M.tramosGuardia(guardiasDe(ds).map(t), guardiasDe(addDays(ds, -1)).map(t)) : []; };
// La guardia en curso, si la hay: { g, resta (min), sale: 'hoy' | 'mañana', avance 0–1 }
function guardiaEnCurso() {
  if (!RAR) return null;
  const nm = minutesNow(), hoy = todayYmd();
  const de = (ds, corre) => guardiasDe(ds).map(g => { const ini = minutesFromTime(g.ent) - corre, dur = RAR.durGuardia(g), fin = ini + dur; return { g, resta: fin - nm, sale: fin > 1440 ? 'mañana' : 'hoy', avance: (nm - ini) / dur, corre: nm >= ini && nm < fin }; }).find(x => x.corre);
  return de(hoy, 0) || de(addDays(hoy, -1), 1440) || null;
}

// ---------- Header & WeekStrip ----------
const TITULOS = {
  viewSemana: ['Semana', 'Cómo se reparten tus horas. Toca un día para abrirlo.'],
  viewGuardias: ['Guardias', 'Tu rol, tus vacaciones y los cambios de un día.'],
  viewRutinas: ['Rutinas', 'Un día completo con un toque, o solo, según tu rol.'],
  viewHistorial: ['Avances', 'Cómo van tus últimas semanas.']
};
function renderHeader(doneCount, totalCount) {
  const isDay = activeView === 'viewDay';
  const subtitle = $('#headerSubtitle');

  if (isDay) {
    const cerca = Math.abs(diasEntre(todayYmd(), currentDay)) <= 1;
    $('#headerEyebrow').textContent = cerca ? `${weekdayName(currentDay)} · ${longDate(currentDay)}` : fullDate(currentDay);
    $('#headerTitle').textContent = dayTitle(currentDay);
  } else {
    $('#headerEyebrow').textContent = 'Ritmo';
    [$('#headerTitle').textContent, subtitle.textContent] = TITULOS[activeView];
  }
  subtitle.classList.toggle('hidden', isDay);
  $('#todayBtn').classList.toggle('hidden', !isDay || isToday(currentDay));
  $('#progressWrap').classList.toggle('hidden', !isDay);
  $('#weekBar').classList.toggle('hidden', !isDay);
  $('#fab').classList.toggle('hidden', !['viewDay', 'viewSemana'].includes(activeView));

  if (isDay) {
    const pct = totalCount ? doneCount / totalCount : 0;
    const C = 122.52;
    $('#dayProgressRing').style.strokeDashoffset = (C * (1 - pct)).toFixed(2);
    $('#dayProgressText').textContent = `${doneCount}/${totalCount}`;
    $('#progressWrap').classList.toggle('perfect', totalCount > 0 && doneCount === totalCount);
  }
}

function renderGuardiaBanner() {
  const el = $('#guardiaBanner'), hoy = isToday(currentDay), gs = getGuardiaStatus(currentDay);
  el.className = 'guardia-banner';
  const pinta = (titulo, sub, botones) => pintar(el, `<div class="guardia-banner-copy"><b>${titulo}</b><small>${sub}</small></div>${botones ? `<div class="guardia-banner-btns">${botones}</div>` : ''}`);
  const irRol = '<button type="button" class="btn-soft sm" data-ver-rol>Ver rol</button>';
  if (gs.vacaciones && gs.status !== 'guardia') {
    el.classList.add('is-vacaciones');
    pinta('🌴 Vacaciones', `Hasta el ${esc(fullDate(gs.vacaciones.hasta))}${gs.vacaciones.nota ? ` · ${esc(gs.vacaciones.nota)}` : ''}.`, irRol);
    return;
  }
  if (!gs.rol) {
    if (ajustes.sinRol || !hoy || !RAR || esNuevo) { el.classList.add('hidden'); return; }
    pinta('¿Haces guardias?', 'Pon tu rol: tu día, tu semana y tus rutinas se acomodan solos.', '<button type="button" class="btn-primary sm" data-poner-rol>Poner mi rol</button><button type="button" class="btn-soft sm" data-sin-rol>No hago</button>');
    return;
  }
  // Rutina de guardia o posguardia: se ofrece si no se pone sola y no está ya en el día
  const tpl = templates.find(t => t.id === `tpl-${gs.status}`);
  const rutina = tpl && !tpl.auto && currentDay >= todayYmd() && !yaAplicada(tpl, currentDay) ? `<button type="button" class="btn-soft sm" data-apply-guardia="${esc(tpl.id)}">Aplicar rutina</button>` : '';
  const curso = hoy ? guardiaEnCurso() : null;
  const prox = gs.nextDate && gs.daysUntil > 0 ? `Próxima guardia: ${esc(RAR.fechaCorta(gs.nextDate))}${hoy ? ` (${cuando(gs.nextDate)})` : ''}.` : '';
  if (curso) {
    el.classList.add('is-guardia');
    pinta('🏥 Estás de guardia', `${esc(curso.g.nombre)} · sales ${curso.sale} a las ${curso.g.sal}, en ${formatDuration(curso.resta)}.`, rutina || irRol);
  } else if (gs.status === 'guardia') {
    const g = gs.guardias[0];
    el.classList.add('is-guardia');
    pinta(hoy ? '🏥 Hoy te toca guardia' : '🏥 Día de guardia', `${esc(g.nombre)} · ${g.ent} a ${g.sal}.`, rutina || irRol);
  } else if (gs.status === 'posguardia') {
    el.classList.add('is-posguardia');
    pinta('😴 Posguardia', prox || 'Día de recuperación.', rutina || irRol);
  } else if (prox) {
    pinta('Sin guardia', prox, irRol);
  } else el.classList.add('hidden');
}

function etiquetaDia(ds, n) {
  const v = RAR && RAR.vacacionDe(ds), t = tipoDia(ds);
  return `${weekdayName(ds)} ${fullDate(ds)}${isToday(ds) ? ', hoy' : ''}${t !== 'libre' ? `, ${t}` : ''}${v ? ', vacaciones' : ''}${n ? `, ${plural(n, 'actividad', 'actividades')}` : ''}`;
}

function renderWeekStrip() {
  const start = startOfWeek(currentDay);
  let html = '';
  for (let i = 0; i < 7; i++) {
    const ds = addDays(start, i);
    const active = ds === currentDay;
    const today = isToday(ds);
    const items = dayActs(ds);
    const tipo = tipoDia(ds);
    const rolTag = tipo === 'guardia' ? '<span class="wd-rol g">G</span>' : tipo === 'posguardia' ? '<span class="wd-rol p">P</span>' : RAR && RAR.vacacionDe(ds) ? '<span class="wd-rol v">V</span>' : '';
    const dots = items.slice(0, 3).map(a => `<i style="background:${esc(a.color || DEFAULT_COLOR)}"></i>`).join('');
    html += `<button type="button" class="wday ${active ? 'active' : ''} ${today ? 'today' : ''}" data-day="${ds}" aria-label="${esc(etiquetaDia(ds, items.length))}"${active ? ' aria-current="date"' : ''}>
      <span class="wd-dow">${dowLetter(ds)}</span>
      <span class="wd-num">${parseYmd(ds).getDate()}</span>
      ${rolTag}
      <span class="wd-dots">${dots}</span>
    </button>`;
  }
  pintar($('#weekStrip'), html);
}

// ---------- TAB 1: HOY ----------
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
  pintar(el, `
    <div class="now-blob-1" aria-hidden="true"></div>
    <div class="now-blob-2" aria-hidden="true"></div>
    <div class="now-content">
      <div class="now-top">
        <span class="now-badge">${running ? '<i class="now-live-dot"></i>Ahora' : 'Siguiente'}</span>
        <span class="now-time">${esc(currentAct.start)} – ${clockFromMinutes(end)}</span>
      </div>
      <div class="now-main">
        <button type="button" class="now-left" data-edit="${esc(currentAct.id)}">
          <div class="now-title-line">
            <span class="now-emoji">${esc(currentAct.emoji || '✨')}</span>
            <span class="now-title">${esc(currentAct.title)}</span>
          </div>
          <div class="now-meta">
            ${formatDuration(dur)}${steps.length ? ` · ${plural(steps.length, 'paso', 'pasos')}` : ''}${running ? ` · quedan ${formatDuration(end - nm)}` : ` · en ${formatDuration(start - nm)}`}
          </div>
        </button>
        <div class="now-btns">
          <button type="button" class="now-check-btn" data-toggle="${esc(currentAct.id)}" aria-label="Marcar como hecha">${ICONS.check}</button>
          <button type="button" class="now-play-btn" data-focus="${esc(currentAct.id)}" aria-label="Enfocar ${esc(currentAct.title)}">${ICONS.play}</button>
        </div>
      </div>
      ${running ? `<div class="now-bar"><i style="width:${(elapsed * 100).toFixed(1)}%"></i></div>` : ''}
    </div>
  `);
}

function activityRowHTML(a, opts) {
  opts = opts || {};
  const color = a.color || DEFAULT_COLOR;
  const done = !!marks[markKey(a, currentDay)];
  const isAny = !!a.anytime || !a.start;
  const steps = a.steps || [];
  const doneSteps = steps.filter((_, i) => marks[markKey(a, currentDay, i)]).length;
  const sc = scenes.find(x => x.id === a.scene && x.atajo);
  const punto = '<span class="meta-dot"></span>';

  const stepsHTML = steps.length && !done ? `
    <div class="act-steps">
      ${steps.map((st, i) => `
        <label class="step-row">
          <input type="checkbox" data-step="${esc(a.id)}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
          <span>${esc(st)}</span>
        </label>`).join('')}
    </div>` : '';

  return `<div class="surface tap act-card ${done ? 'done' : ''}" style="--c:${esc(color)}">
    <div class="act-main">
      <button type="button" class="act-open" data-edit="${esc(a.id)}">
        <span class="act-icon">${esc(a.emoji || '✨')}</span>
        <span class="act-info">
          <span class="act-title-row">
            <span class="act-title">${esc(a.title)}</span>
            ${a.repeat && a.repeat !== 'none' ? ICONS.repeat : ''}
          </span>
          <span class="act-meta">
            <span class="act-meta-item">${ICONS.clock}${isAny ? 'Sin hora' : esc(a.start)}${a.movida ? ' (movida hoy)' : ''}</span>
            ${punto}<span class="act-meta-item">${formatDuration(a.dur)}</span>
            ${steps.length ? `${punto}<span class="act-meta-item">${doneSteps}/${steps.length} pasos</span>` : ''}
            ${Number(a.remindMin) > 0 && !done && !isAny ? `${punto}<span class="act-rem-pill">🔔 -${Number(a.remindMin)}m</span>` : ''}
            ${sc ? `${punto}<span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
          ${opts.empalme ? `<span class="act-empalme">Se empalma con ${esc(opts.empalme)}</span>` : ''}
          ${enlaceSeguro(a.sourceHref) ? `<a class="act-app-link" href="${esc(a.sourceHref)}" data-app-href="${esc(a.sourceHref)}">Abrir en ${esc(a.sourceLabel || a.sourceApp || 'App')} →</a>` : ''}
        </span>
      </button>
      <div class="act-right">
        ${opts.tarde ? `<button type="button" class="chip-btn act-mover" data-mover="${esc(a.id)}" aria-label="Mover ${esc(a.title)}">Mover</button>` :
          !done ? `<button type="button" class="act-focus-btn" data-focus="${esc(a.id)}" aria-label="Enfocar ${esc(a.title)}" title="Modo enfoque">${ICONS.play}</button>` : ''}
        <button type="button" class="act-check" data-toggle="${esc(a.id)}" aria-label="${done ? 'Marcar como pendiente' : 'Marcar como hecha'}: ${esc(a.title)}" aria-pressed="${done}">${ICONS.check}</button>
      </div>
    </div>
    ${stepsHTML}
  </div>`;
}

function sectionHTML(title, filas, n, extra) {
  if (!filas.length) return '';
  return `<section class="day-section">
    <div class="section-head">
      <h2 class="eyebrow">${title}</h2>
      ${extra || `<span class="section-count">${n}</span>`}
    </div>
    <div class="rows-stack">${filas.join('')}</div>
  </section>`;
}
const huecoHTML = ([ini, fin]) => `<button type="button" class="hueco" data-hueco="${clockFromMinutes(ini)}" data-min="${fin - ini}" aria-label="Agregar algo en tu rato libre de ${clockFromMinutes(ini)} a ${clockFromMinutes(fin)}"><span>Libre ${formatDuration(fin - ini)}</span><small>${clockFromMinutes(ini)} a ${clockFromMinutes(fin)}</small>${ICONS.plus}</button>`;

// Ocupado del día en minutos, sin lo ya hecho ni la guardia de fondo.
const ocupadoDe = (rows, hecha) => rows.filter(a => !M.esRol(a) && !hecha(a)).map(M.intervalo).filter(Boolean);
const limitesDia = () => { const d = minutesFromTime(ajustes.despertar) ?? 360, f = minutesFromTime(ajustes.dormir) ?? 1350; return [d, f > d ? f : f + 1440]; };

function renderDay() {
  const rows = dayActs(currentDay), hoy = isToday(currentDay), nm = minutesNow();
  const hecha = a => !!marks[markKey(a, currentDay)];
  const g = M.clasificar(rows, { hecha, ahora: nm, esHoy: hoy });
  const emp = M.empalmes(rows.filter(a => !hecha(a)));
  const cabeza = g.ahora || g.siguiente;
  const [desde, hasta] = limitesDia();

  renderHeader(g.hechas.length, rows.length);
  renderWeekStrip();
  renderGuardiaBanner();
  renderNowCard(cabeza, nm);

  // Lo que sigue, con los ratos libres de 45 min o más entre una cosa y otra (en guardia no hay ratos libres que ofrecer)
  const conHuecos = currentDay >= todayYmd() && tipoDia(currentDay) !== 'guardia' && rows.length > 0;
  const ocupado = ocupadoDe(rows, hecha), ini = hoy ? Math.max(desde, Math.ceil(nm / 15) * 15) : desde;
  const libres = conHuecos ? M.huecos(ocupado, ini, hasta, 45).filter(([a]) => a < 1440 && (!hoy || !g.siguiente || a > minutesFromTime(g.siguiente.start))) : [];
  const linea = g.siguientes.map(a => ({ t: minutesFromTime(a.start), html: activityRowHTML(a, { empalme: emp[a.id] }) }))
    .concat(libres.map(h => ({ t: h[0], html: huecoHTML(h) }))).sort((a, b) => a.t - b.t).map(x => x.html);
  const total = M.unirIntervalos(rows.filter(a => !M.esRol(a)).map(M.intervalo).filter(Boolean)).reduce((s, [a, b]) => s + b - a, 0) + rows.filter(a => !M.intervalo(a)).reduce((s, a) => s + (Number(a.dur) || 0), 0);
  const libre = conHuecos ? M.huecos(ocupado, ini, hasta, 15).reduce((s, [a, b]) => s + b - a, 0) : 0;

  $('#dayEmpty').classList.toggle('hidden', rows.length > 0);
  $('#emptyBienvBtn').classList.toggle('hidden', !esNuevo);
  $('#emptyDemoBtn').classList.toggle('hidden', !esNuevo);
  $('#emptyTplBtn').classList.toggle('hidden', esNuevo);
  $('#emptyAddBtn').className = `${esNuevo ? 'btn-soft' : 'btn-primary'} sm`;
  $('#emptyTitle').textContent = esNuevo ? 'Bienvenido a Ritmo' : 'Tu día está en blanco';
  $('#emptyText').innerHTML = esNuevo ? 'Arma tu semana en un minuto: rol de guardias, hospital, estudio y descanso.' : 'Toca <b>+</b> y escribe o dicta: «Estudiar sepsis 8 pm 45 min».';

  pintar($('#daySections'), [
    sectionHTML('Quedó pendiente', g.vencidas.map(a => activityRowHTML(a, { tarde: !M.esRol(a) })), g.vencidas.length, `<span class="section-btns">${g.vencidas.length > 1 ? '<button type="button" class="btn-soft sm" data-ya-lo-hice>Ya lo hice</button>' : ''}<button type="button" class="btn-soft sm" data-acomodar>Acomodar</button></span>`),
    sectionHTML(hoy ? 'Lo que sigue' : currentDay < todayYmd() ? 'Sin marcar' : 'Programadas', linea, g.siguientes.length, currentDay < todayYmd() && g.siguientes.length > 1 ? '<span class="section-btns"><button type="button" class="btn-soft sm" data-ya-lo-hice>Ya lo hice</button></span>' : ''),
    sectionHTML('En cualquier momento', g.sinHora.map(a => activityRowHTML(a)), g.sinHora.length),
    g.hechas.length ? `<details class="day-section hechas" ${hechasAbiertas ? 'open' : ''}><summary class="section-head"><span class="eyebrow">Hechas</span><span class="section-count">${g.hechas.length}</span></summary><div class="rows-stack">${g.hechas.map(a => activityRowHTML(a)).join('')}</div></details>` : '',
    rows.length ? `<p class="day-pie">Planeado ${formatDuration(total)}${libre ? ` · Libre ${formatDuration(libre)}${hoy ? ` hasta las ${clockFromMinutes(hasta)}` : ''}` : ''}</p>` : ''
  ].join(''));
}

// ---------- TAB 4: RUTINAS ----------
const TEXTO_AUTO = { guardia: 'Sola en tus guardias', posguardia: 'Sola en posguardia', libre: 'Sola en días sin guardia' };
function renderRutinas() {
  renderHeader(0, 0);
  $('#rutinaTargetTitle').textContent = dayTitle(routineTargetDay);
  $('#rutinaTargetDate').textContent = mayus(`${weekdayName(routineTargetDay)} · ${fullDate(routineTargetDay)}`);
  $('#rutinaTargetInput').value = routineTargetDay;

  if (!templates.length) {
    $('#routinesList').innerHTML = `<div class="empty-card">
      <h2>Todavía no hay rutinas</h2>
      <p>Crea una, o arma un día en <b>Hoy</b> y guárdalo aquí para reutilizarlo.</p>
    </div>`;
    return;
  }

  $('#routinesList').innerHTML = templates.map(r => {
    const items = r.items || [], mins = items.reduce((s, it) => s + (Number(it.dur) || 0), 0);
    return `<div class="surface tap routine-card">
      <div class="routine-top">
        <span class="routine-icon">${esc(r.emoji || '📌')}</span>
        <div class="routine-info">
          <div class="routine-name">${esc(r.name)}</div>
          <div class="routine-meta">${plural(items.length, 'actividad', 'actividades')} · ${formatDuration(mins)}</div>
        </div>
      </div>
      <div class="routine-chips">
        ${items.slice(0, 5).map(it => `<span class="r-chip"><i style="background:${esc(it.color || DEFAULT_COLOR)}"></i>${esc(it.emoji)} ${esc(it.title)}</span>`).join('')}
        ${items.length > 5 ? `<span class="r-chip">+${items.length - 5} más</span>` : ''}
      </div>
      <div class="routine-btns">
        ${r.auto ? `<span class="routine-auto">${ICONS.repeat}${TEXTO_AUTO[r.auto] || ''}</span>` : ''}
        <button type="button" class="btn-soft sm" data-edit-routine="${esc(r.id)}" aria-label="Editar ${esc(r.name)}">Editar</button>
        ${r.auto ? '' : `<button type="button" class="apply-pill" data-apply-routine="${esc(r.id)}" aria-label="Aplicar ${esc(r.name)} a ${esc(dayTitle(routineTargetDay).toLowerCase())}">${ICONS.play}Aplicar a ${esc(dayTitle(routineTargetDay).toLowerCase())}</button>`}
      </div>
    </div>`;
  }).join('');
}

const claveTpl = (tpl, ds) => `tpl:${tpl.id}:${ds}`;
const yaAplicada = (tpl, ds) => acts.some(a => String(a.sourceKey || '').startsWith(`${claveTpl(tpl, ds)}:`));
async function aplicarRutina(tpl, ds) {
  if (!tpl) return;
  if (yaAplicada(tpl, ds) && !await confirmSheet(`«${tpl.name}» ya está en ${dayTitle(ds).toLowerCase()}. ¿La agrego otra vez?`, { title: 'Rutina repetida', confirmLabel: 'Agregar' })) return;
  currentDay = ds;
  switchView('viewDay');
  conDeshacer(`«${tpl.name}» en ${dayTitle(ds).toLowerCase()}`, () => {
    (tpl.items || []).forEach(({ iid, ...it }) => acts.push({ remindMin: 15, ...it, id: uid(), date: ds, repeat: 'none', steps: [...(it.steps || [])], cat: M.catDe(it), sourceKey: `${claveTpl(tpl, ds)}:${uid()}` })); // clave propia: el calendario del teléfono las distingue
  });
}

// Rutinas que se ponen solas: cada actividad se repite solo en ese tipo de día. Al cambiar la rutina se actualizan; al quitarla
// terminan ayer, para no perder lo que ya se hizo.
function sincronizarAutomaticas() {
  const hoy = todayYmd(), vivas = new Set();
  let cambio = false;
  templates.forEach(t => {
    if (!t.auto) return;
    (t.items || []).forEach(it => {
      if (!it.iid) { it.iid = uid(); cambio = true; }
      const k = `rut:${t.id}:${it.iid}`, a = acts.find(x => x.sourceKey === k);
      const datos = { emoji: it.emoji || '✨', title: it.title, start: it.start || '', dur: Number(it.dur) || 30, color: it.color || DEFAULT_COLOR, anytime: !!it.anytime || !it.start, steps: [...(it.steps || [])], scene: it.scene || '', remindMin: it.remindMin ?? 15, cat: M.catDe(it), repeat: 'daily', solo: [t.auto] };
      vivas.add(k);
      if (!a) { acts.push({ id: uid(), date: hoy, ...datos, sourceKey: k }); cambio = true; }
      else if (Object.keys(datos).some(p => JSON.stringify(a[p]) !== JSON.stringify(datos[p]))) { Object.assign(a, datos); cambio = true; }
    });
  });
  acts = acts.filter(a => {
    if (!/^rut:/.test(a.sourceKey || '') || vivas.has(a.sourceKey)) return true;
    cambio = true;
    if (a.date >= hoy) return false;
    a.hasta = addDays(hoy, -1);
    a.sourceKey = 'rutx:' + a.sourceKey.slice(4);
    return true;
  });
  if (cambio) save();
}
// Las guardias como actividad del día (con aviso 1 h antes), 60 días adelante. Se rehace cuando cambia el rol o el día.
function sincronizarGuardiasEnDia() {
  if (!RAR) return;
  const hoy = todayYmd(), esDeRol = a => /^rol:/.test(a.sourceKey || '') && a.date >= hoy, hay = acts.some(esDeRol);
  if (ajustes.guardiasEnDia === undefined) return; // las que se enviaron con v1.4 se quedan como estaban hasta que toque su rol
  if (!ajustes.guardiasEnDia) {
    if (hay) { acts = acts.filter(a => !esDeRol(a)); save(); }
    return;
  }
  const m = rolModelo(), huella = JSON.stringify([hoy, m.guardias, m.vacaciones, m.cambios]);
  if (ajustes.rolSync === huella && (hay || !m.guardias.length)) return;
  save();
  if (!RAR.syncRolToRitmo(60).ok) { acts = acts.filter(a => !esDeRol(a)); save(); }
  acts = leerActs(store.get('acts', acts));
  ajustes.rolSync = huella;
  guardarAjustes();
}

// ---------- Confetti (Base44 exact colors) + Chime + Toast ----------
let toastTimer;
// Quita el botón «Deshacer» vigente: ya venció o hubo otro cambio después
function soltarDeshacer() {
  const el = $('#toast'), btn = $('#toastBtn');
  if (!btn.onclick) return;
  btn.onclick = null;
  btn.classList.add('hidden');
  el.classList.remove('con-boton', 'show');
}
function toast(msg, deshacer, ms) {
  const el = $('#toast'), btn = $('#toastBtn');
  // Sobre una hoja abierta, el aviso va dentro de ella: si no, queda detrás del fondo
  const abiertas = document.querySelectorAll('dialog[open]');
  (abiertas[abiertas.length - 1] || document.body).appendChild(el);
  $('#toastTxt').textContent = msg;
  btn.classList.toggle('hidden', !deshacer);
  btn.onclick = deshacer || null;
  el.classList.toggle('con-boton', !!deshacer);
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { el.classList.remove('show'); soltarDeshacer(); }, ms || (deshacer ? 7000 : 2300));
}

function celebrate() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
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

// En el iPhone el sonido solo se puede preparar con un toque: se prepara al empezar a enfocar y se usa al terminar.
let audioCtx = null;
function prepararSonido() {
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
  } catch {}
}
function playChime() {
  if (!soundOn) return;
  prepararSonido();
  const ctx = audioCtx;
  if (!ctx) return;
  try {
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
  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(body ? `${title} · ${body}` : title, null, 8000); return; }
  const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
  const opts = { body, icon: 'icon-192.png', badge: 'icon-192.png', data: { url: url || './' } };
  if (reg) reg.showNotification(title, opts);
  else new Notification(title, { body });
}

// Escena = un atajo de la app Atajos del iPhone. (Los webhooks de versiones anteriores ya no corren: la página no permite
// conexiones a otros sitios desde el cierre de seguridad de dic 2026. Su dirección guardada no se borra.)
const urlAtajo = nombre => `shortcuts://run-shortcut?name=${encodeURIComponent(nombre)}`;
function triggerScene(s) {
  if (!s.atajo) { openSceneDialog(s); toast('Escribe el nombre de tu atajo'); return; }
  if (!/iPhone|iPad|iPod|Mac OS X/.test(navigator.userAgent)) { toast('Los atajos funcionan en iPhone, iPad y Mac'); return; }
  window.location.href = urlAtajo(s.atajo);
}

// ---------- FocusOverlay ----------
function syncSoundBtn() {
  $('#focusSoundBtn').innerHTML = soundOn ? ICONS.soundOn : ICONS.soundOff;
  $('#focusSoundBtn').setAttribute('aria-pressed', soundOn);
}
let candadoPantalla = null;
async function pantallaEncendida(si) {
  try {
    if (si && !candadoPantalla && navigator.wakeLock && !document.hidden) {
      candadoPantalla = await navigator.wakeLock.request('screen');
      candadoPantalla.addEventListener('release', () => { candadoPantalla = null; });
    } else if (!si && candadoPantalla) { const c = candadoPantalla; candadoPantalla = null; await c.release(); }
  } catch { candadoPantalla = null; }
}

function armarFases(segTrabajo) {
  focusFases = M.fases(segTrabajo, ajustes.modoEnfoque);
  focusTotal = M.totalFases(focusFases);
  focusRemaining = focusTotal;
  focusFase = 0;
  focusContado = 0;
  focusEndAt = Date.now() + focusRemaining * 1000;
}
const focusPasado = () => Math.max(0, focusTotal - focusRemaining);

// Suma a Avances los segundos de enfoque de verdad (sin descansos ni pausas) que faltan de contar.
function contarEnfoque() {
  const a = acts.find(x => x.id === focusActId);
  if (!a || !focusFases.length) return;
  const seg = Math.round(M.trabajoHasta(focusFases, focusPasado())), extra = seg - focusContado;
  if (extra < 5) return;
  const dia = todayYmd(), c = M.catDe(a);
  enfoque[dia] = enfoque[dia] || {};
  enfoque[dia][c] = (enfoque[dia][c] || 0) + extra;
  focusContado = seg;
  store.set('enfoque', enfoque);
}

function openFocus(id) {
  const a = dayActs(currentDay).find(x => x.id === id) || acts.find(x => x.id === id);
  if (!a) return;
  prepararSonido();
  focusActId = a.id;
  focusDay = currentDay;

  const isAny = !!a.anytime || !a.start;
  const sSec = isAny ? 0 : (minutesFromTime(a.start) || 0) * 60;
  const durSec = Math.max(60, (Number(a.dur) || 25) * 60);
  const eSec = sSec + durSec;
  const nSec = secondsNow();
  const isLive = !isAny && isToday(currentDay) && nSec >= sSec && nSec < eSec && !M.esRol(a);

  armarFases(isLive ? (eSec - nSec) : durSec);
  focusRunning = true;

  const ov = $('#focusOverlay');
  ov.style.setProperty('--fc', a.color || DEFAULT_COLOR);
  $('#focusEmoji').textContent = a.emoji || '✨';
  $('#focusTitle').textContent = a.title;
  $('#focusDuration').textContent = formatDuration(a.dur || 25);

  const sc = scenes.find(x => x.id === a.scene && x.atajo);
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
    <label class="step-row" style="--c:${esc(a.color || DEFAULT_COLOR)}">
      <input type="checkbox" data-fstep="${esc(a.id)}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
      <span>${esc(st)}</span>
    </label>`).join('');

  syncSoundBtn();
  updateFocusUI();
  ov.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  clearInterval(focusTimer);
  focusTimer = setInterval(tickFocus, 250);
  pantallaEncendida(true);
  $('#focusToggle').focus();
}

function updateFocusUI() {
  const C = 703.72;
  const f = M.faseEn(focusFases, focusPasado());
  const ciclos = focusFases.filter(x => x.tipo === 'enfoque').length;
  const ratio = f.seg > 0 ? Math.max(0, Math.min(1, f.resta / f.seg)) : 0;
  $('#focusRing').style.strokeDashoffset = (C * (1 - ratio)).toFixed(2);
  $('#focusPie').style.setProperty('--pie', `${(ratio * 100).toFixed(2)}%`);
  $('#focusClock').textContent = fmtClockSec(f.resta);
  $('#focusState').textContent = f.fin ? 'Tiempo cumplido' : (f.tipo === 'descanso' ? 'Descanso' : ciclos > 1 ? `Enfoque ${f.n} de ${ciclos}` : focusRunning ? 'En curso' : 'En pausa') + (ciclos > 1 && !focusRunning ? ' · en pausa' : '');
  $('#focusOverlay').classList.toggle('en-descanso', f.tipo === 'descanso' && !f.fin);
  $('#focusToggle').innerHTML = focusRunning ? `${ICONS.pause}<span>Pausar</span>` : `${ICONS.play}<span>Reanudar</span>`;
  document.querySelectorAll('#focusModos [data-modo]').forEach(b => { const on = b.dataset.modo === ajustes.modoEnfoque; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
}

function tickFocus() {
  if (!focusRunning || !focusEndAt) return;
  focusRemaining = Math.max(0, (focusEndAt - Date.now()) / 1000);
  updateFocusUI();
  const f = M.faseEn(focusFases, focusPasado());
  if (f.fin) {
    focusRunning = false;
    clearInterval(focusTimer);
    contarEnfoque();
    updateFocusUI();
    pantallaEncendida(false);
    playChime();
    if (navigator.vibrate) navigator.vibrate([100, 60, 100]);
    toast('¡Bloque terminado!');
  } else if (f.i !== focusFase) {
    focusFase = f.i;
    contarEnfoque();
    playChime();
    if (navigator.vibrate) navigator.vibrate([80, 50, 80]);
    toast(f.tipo === 'descanso' ? `Descansa ${formatDuration(f.seg / 60)}` : 'De vuelta al enfoque');
  }
}

function closeFocus() {
  clearInterval(focusTimer);
  contarEnfoque();
  focusRunning = false;
  focusActId = null;
  pantallaEncendida(false);
  $('#focusOverlay').classList.add('hidden');
  document.body.style.overflow = '';
  renderActiveView();
}

$('#focusClose').onclick = closeFocus;
$('#focusSoundBtn').onclick = () => { soundOn = !soundOn; save(); syncSoundBtn(); toast(soundOn ? 'Sonido activado' : 'Sonido silenciado'); };
$('#focusToggle').onclick = () => {
  prepararSonido();
  if (focusRemaining <= 0) armarFases(M.trabajoHasta(focusFases, focusTotal));
  focusRunning = !focusRunning;
  if (focusRunning) {
    focusEndAt = Date.now() + focusRemaining * 1000;
    clearInterval(focusTimer);
    focusTimer = setInterval(tickFocus, 250);
  } else {
    clearInterval(focusTimer);
    contarEnfoque();
  }
  pantallaEncendida(focusRunning);
  updateFocusUI();
};
$('#focusModos').addEventListener('click', e => {
  const b = e.target.closest('[data-modo]');
  if (!b || b.dataset.modo === ajustes.modoEnfoque) return;
  contarEnfoque();
  const resta = M.trabajoHasta(focusFases, focusTotal) - M.trabajoHasta(focusFases, focusPasado());
  ajustes.modoEnfoque = b.dataset.modo;
  guardarAjustes();
  armarFases(Math.max(60, resta));
  updateFocusUI();
});
$('#focusAdd5').onclick = () => {
  const f = M.faseEn(focusFases, focusPasado());
  if (f.fin) { armarFases(300); }
  else {
    const i = focusFases[f.i].tipo === 'enfoque' ? f.i : f.i + 1; // en el descanso, los 5 min van al siguiente ciclo
    focusFases[i].seg += 300;
    focusRemaining += 300;
    focusTotal += 300;
    if (focusRunning) focusEndAt = Date.now() + focusRemaining * 1000;
  }
  updateFocusUI();
  toast('+5 min añadidos');
};
$('#focusDone').onclick = () => {
  const a = acts.find(x => x.id === focusActId);
  if (a) {
    marks[markKey(a, focusDay)] = 1;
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
  const k = `${id}|${focusDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
});

// ---------- ActivityDialog ----------
function nextSlot() {
  if (!isToday(currentDay)) {
    const [desde, hasta] = limitesDia(), h = M.huecos(ocupadoDe(dayActs(currentDay), () => false), Math.max(desde, 540), hasta, 30)[0];
    return clockFromMinutes(h ? h[0] : 540);
  }
  const m = Math.ceil((minutesNow() + 1) / 15) * 15;
  return clockFromMinutes(Math.min(m, 1425));
}

let pickedCat = 'personal', pickedDias = [], pickedSolo = [];
let defecto = null;           // lo que lleva la hoja si el texto no dice otra cosa (solo al crear)
let captura = null;           // lo que se entendió del texto
const tocados = new Set();    // campos que el médico ya puso a mano: la captura no los pisa

function paintPalette() {
  $('#fColors').innerHTML = PALETTE.map(p =>
    `<button type="button" class="swatch ${p.hex.toLowerCase() === pickedColor.toLowerCase() ? 'on' : ''}" data-color="${p.hex}" style="background:${p.hex}" aria-label="${p.name}" aria-pressed="${p.hex.toLowerCase() === pickedColor.toLowerCase()}" title="${p.name}"></button>`
  ).join('');
}
const marcarChips = (sel, dato, vals) => document.querySelectorAll(`${sel} [data-${dato}]`).forEach(b => { const on = vals.includes(b.dataset[dato]); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
const pintarCats = () => marcarChips('#fCats', 'cat', [pickedCat]);
function ponerCat(id) {
  const c = M.categoria(id);
  pickedCat = id;
  if (!tocados.has('emoji')) $('#fEmoji').value = (captura && captura.emoji) || c.emoji;
  if (!tocados.has('color')) { pickedColor = c.color; paintPalette(); }
  pintarCats();
}

function syncAnytimeUI() {
  const any = $('#fAnytime').checked;
  $('#startWrap').classList.toggle('hidden', any);
  $('#fStart').required = !any;
}
function syncRepeatUI() {
  const rep = $('#fRepeat').value, repite = rep !== 'none', hayRol = rolModelo().guardias.length > 0;
  $('#fDiasWrap').classList.toggle('hidden', rep !== 'dias');
  $('#fSoloWrap').classList.toggle('hidden', !repite || !(hayRol || pickedSolo.length));
  $('#fHastaWrap').classList.toggle('hidden', !repite);
  $('#fDate').previousElementSibling.textContent = repite ? 'Desde el día' : 'Día';
  marcarChips('#fDias', 'dia', pickedDias.map(String));
  marcarChips('#fSolo', 'solo', pickedSolo.length ? pickedSolo : ['guardia', 'posguardia', 'libre']);
}
function syncDurChips() {
  const val = Number($('#fDur').value);
  document.querySelectorAll('#durChips .chip-btn').forEach(b => { const on = Number(b.dataset.dur) === val; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
}
function ponerAviso(min) {
  const s = $('#fRemind');
  if (![...s.options].some(o => Number(o.value) === min)) s.add(new Option(`${formatDuration(min)} antes`, String(min)));
  s.value = String(min);
}
function resumenMas() {
  const n = $('#fSteps').value.split('\n').filter(x => x.trim()).length;
  $('#fMasResumen').textContent = [n ? plural(n, 'paso', 'pasos') : '', Number($('#fRemind').value) ? `aviso ${formatDuration($('#fRemind').value)} antes` : 'aviso al iniciar', $('#fAppLink').selectedOptions[0] && $('#fAppLink').value ? $('#fAppLink').selectedOptions[0].textContent : ''].filter(Boolean).join(' · ');
}

$('#fCats').innerHTML = M.CATEGORIAS.map(c => `<button type="button" class="chip-btn cat-chip" data-cat="${c.id}" style="--c:${c.color}">${c.emoji} ${c.nombre}</button>`).join('');
$('#fDias').innerHTML = [1, 2, 3, 4, 5, 6, 0].map(d => `<button type="button" class="dia-btn" data-dia="${d}" aria-label="${['Domingo', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado'][d]}">${M.DIAS_LETRA[d]}</button>`).join('');
$('#fAppLink').innerHTML = '<option value="">Ninguna</option>' + (RAR ? RAR.APP_CATALOG : []).map(x => `<option value="${esc(x.id)}">${esc(x.id === 'hub' ? 'Resident Assist (Hub)' : x.label)}</option>`).join('');
$('#emojiQuick').innerHTML = QUICK_EMOJIS.map(e => `<button type="button" class="eq-btn" data-em="${e}">${e}</button>`).join('');

$('#fCats').addEventListener('click', e => { const b = e.target.closest('[data-cat]'); if (b) { tocados.add('cat'); ponerCat(b.dataset.cat); } });
$('#fDias').addEventListener('click', e => {
  const b = e.target.closest('[data-dia]');
  if (!b) return;
  const d = Number(b.dataset.dia);
  pickedDias = pickedDias.includes(d) ? pickedDias.filter(x => x !== d) : [...pickedDias, d];
  tocados.add('repeat');
  syncRepeatUI();
});
$('#fSolo').addEventListener('click', e => {
  const b = e.target.closest('[data-solo]');
  if (!b) return;
  const todos = ['guardia', 'posguardia', 'libre'], cur = pickedSolo.length ? pickedSolo : todos;
  const next = cur.includes(b.dataset.solo) ? cur.filter(x => x !== b.dataset.solo) : [...cur, b.dataset.solo];
  pickedSolo = next.length === 3 ? [] : next.length ? todos.filter(x => next.includes(x)) : [b.dataset.solo];
  tocados.add('repeat');
  syncRepeatUI();
});
$('#emojiQuick').addEventListener('click', e => {
  const b = e.target.closest('[data-em]');
  if (b) { $('#fEmoji').value = b.dataset.em; tocados.add('emoji'); }
});
$('#durChips').addEventListener('click', e => {
  const b = e.target.closest('[data-dur]');
  if (!b) return;
  $('#fDur').value = b.dataset.dur;
  tocados.add('dur');
  syncDurChips();
});
[['#fEmoji', 'emoji'], ['#fDate', 'fecha'], ['#fStart', 'start'], ['#fDur', 'dur'], ['#fRepeat', 'repeat'], ['#fRemind', 'remind']].forEach(([s, k]) => $(s).addEventListener('input', () => tocados.add(k)));
$('#fDur').addEventListener('input', syncDurChips);
$('#fRemind').addEventListener('change', resumenMas);
$('#fSteps').addEventListener('input', resumenMas);
$('#fAppLink').addEventListener('change', resumenMas);
$('#fRepeat').addEventListener('change', () => {
  if ($('#fRepeat').value === 'dias' && !pickedDias.length) pickedDias = [parseYmd($('#fDate').value || currentDay).getDay()];
  syncRepeatUI();
});
$('#fAnytime').addEventListener('change', () => { tocados.add('start'); syncAnytimeUI(); });
$('#fColors').addEventListener('click', e => {
  const b = e.target.closest('[data-color]');
  if (b) { pickedColor = b.dataset.color; tocados.add('color'); paintPalette(); }
});

// Captura rápida: lo que se escribe o se dicta llena la hoja, y la línea de abajo dice qué se entendió.
const fechaDicha = ymd => { const n = diasEntre(todayYmd(), ymd); return n >= 0 && n <= 1 ? cuando(ymd) : `${weekdayName(ymd)} ${longDate(ymd)}`; };
function leerCaptura() {
  if (editingActId || !defecto) return;
  const txt = $('#fTitle').value, p = M.parseRapido(txt, { hoy: todayYmd(), ahora: minutesNow() });
  captura = p.algo ? p : null;
  if (!tocados.has('fecha')) $('#fDate').value = p.fecha || defecto.fecha;
  if (!tocados.has('start')) {
    $('#fAnytime').checked = !!(!p.start && p.fecha && !defecto.fijo); // «Pagar la luz el 28» no trae hora: va sin hora
    $('#fStart').value = p.start || defecto.start;
    syncAnytimeUI();
  }
  if (!tocados.has('dur')) { $('#fDur').value = p.dur || defecto.dur; syncDurChips(); }
  if (!tocados.has('repeat')) { $('#fRepeat').value = p.repeat || 'none'; pickedDias = [...p.dias]; pickedSolo = [...p.solo]; syncRepeatUI(); }
  if (!tocados.has('remind')) ponerAviso(p.remindMin ?? 15);
  if (!tocados.has('cat')) ponerCat(p.cat || M.categoriaDeTexto(txt) || 'personal');
  else if (!tocados.has('emoji') && p.emoji) $('#fEmoji').value = p.emoji;
  resumenMas();
  const partes = captura ? [p.fecha && !p.repeat ? fechaDicha(p.fecha) : '', p.repeat ? M.textoRepite(p).toLowerCase().replace(/\b[dlmxjvs]\b/g, x => x.toUpperCase()) : '', p.start, p.dur ? formatDuration(p.dur) : '', p.remindMin ? `aviso ${formatDuration(p.remindMin)} antes` : ''].filter(Boolean) : [];
  $('#fEntendi').innerHTML = partes.length ? `Entendí: <b>${esc(p.titulo || '…')}</b> · ${esc(partes.join(' · '))}` : txt.trim() ? '' : 'Escribe o dicta con día, hora y duración: Ritmo lo acomoda. Sin datos de pacientes.';
}
$('#fTitle').addEventListener('input', leerCaptura);

// `a` = editar; sin `a` = crear, con `pre` { fecha, start, dur, texto } si viene de un rato libre, de otro día o de un enlace.
function openActDialog(a, pre) {
  pre = pre || {};
  const orig = a ? acts.find(x => x.id === a.id) || a : null;
  a = orig;
  editingActId = a ? a.id : null;
  tocados.clear();
  captura = null;
  defecto = a ? null : { fecha: pre.fecha || currentDay, start: pre.start || nextSlot(), dur: pre.dur || 30, fijo: !!pre.start };
  $('#actDialogTitle').textContent = a ? 'Editar actividad' : 'Nueva actividad';
  $('#fEmoji').value = a ? (a.emoji || '✨') : '✨';
  $('#fTitle').value = a ? a.title : (pre.texto || '');
  $('#fDate').value = a ? a.date : defecto.fecha;
  $('#fAnytime').checked = a ? !!a.anytime : false;
  $('#fStart').value = a ? (a.start || nextSlot()) : defecto.start;
  $('#fDur').value = a ? (a.dur || 30) : defecto.dur;
  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  $('#fHasta').value = a && a.hasta ? a.hasta : '';
  pickedDias = a && a.dias ? [...a.dias] : [];
  pickedSolo = a && a.solo ? [...a.solo] : [];
  pickedCat = a ? M.catDe(a) : 'personal';
  ponerAviso(Number(a && a.remindMin != null ? a.remindMin : 15) || 0);
  $('#fAppLink').value = (a && a.sourceApp) || '';
  if ($('#fAppLink').selectedIndex < 0) $('#fAppLink').value = '';
  $('#fSteps').value = a ? (a.steps || []).join('\n') : '';
  pickedColor = a ? (a.color || DEFAULT_COLOR) : M.categoria('personal').color;
  paintPalette();
  pintarCats();
  syncAnytimeUI();
  syncRepeatUI();
  syncDurChips();

  const conAtajo = scenes.filter(s => s.atajo || (a && a.scene === s.id));
  $('#fScene').innerHTML = '<option value="">Ninguno</option>' + conAtajo.map(s => `<option value="${esc(s.id)}">${esc(s.emoji)} ${esc(s.name)}</option>`).join('');
  $('#fScene').value = a ? (a.scene || '') : '';
  resumenMas();

  const rut = a && rutinaDe(a);
  $('#fEntendi').textContent = rut ? `Viene de tu rutina «${rut.tpl.name}» (${TEXTO_AUTO[rut.tpl.auto].toLowerCase()}): lo que cambies aquí cambia en la rutina.` : a && a.repeat && a.repeat !== 'none' ? M.textoRepite(a) : '';
  $('#actForm').classList.toggle('de-rutina', !!rut);
  $('#fMas').open = false;
  $('#delAct').classList.toggle('hidden', !a);
  $('#editQuickBar').classList.toggle('hidden', !a);
  const repite = !!(a && a.repeat && a.repeat !== 'none');
  $('#skipToday').classList.toggle('hidden', !repite);
  $('#skipToday').textContent = isToday(currentDay) ? 'Omitir solo hoy' : 'Omitir solo ese día';
  $('#postponeAct').classList.toggle('hidden', !a || repite);
  $('#actDialog').showModal();
  $('#actDialog').scrollTop = 0;
  if (!a) { leerCaptura(); $('#fTitle').focus(); }
}

// La rutina automática de la que viene una actividad: { tpl, item }
function rutinaDe(a) {
  const [, t, i] = /^rut:(.+):([^:]+)$/.exec(a.sourceKey || '') || [];
  const tpl = t && templates.find(x => x.id === t), item = tpl && (tpl.items || []).find(x => x.iid === i);
  return item ? { tpl, item } : null;
}
const borrarAviso = (id, ds) => { delete fired[`${id}|${ds}`]; delete fired[`pre|${id}|${ds}`]; };

alEnviar('#actForm', '#actDialog', () => {
  const anytime = $('#fAnytime').checked, repeat = $('#fRepeat').value, repite = repeat !== 'none';
  const data = {
    emoji: $('#fEmoji').value.trim() || '✨',
    title: (captura && captura.titulo) || $('#fTitle').value.trim(),
    cat: pickedCat,
    anytime,
    start: anytime ? '' : $('#fStart').value,
    dur: Math.min(1440, Math.max(5, Number($('#fDur').value) || 30)),
    color: pickedColor,
    repeat: repeat === 'dias' && !pickedDias.length ? 'weekly' : repeat,
    remindMin: Number($('#fRemind').value) || 0,
    steps: $('#fSteps').value.split('\n').map(s => s.trim()).filter(Boolean),
    scene: $('#fScene').value
  };
  const appInfo = (RAR && RAR.APP_CATALOG.find(x => x.id === $('#fAppLink').value)) || null;
  const extra = {
    date: $('#fDate').value || currentDay,
    dias: data.repeat === 'dias' ? [...pickedDias].sort() : undefined,
    solo: repite && pickedSolo.length ? [...pickedSolo] : undefined,
    hasta: repite && $('#fHasta').value ? $('#fHasta').value : undefined
  };
  const poner = a => {
    if (a.mov && (a.start !== data.start || !!a.anytime !== anytime)) delete a.mov;
    Object.assign(a, data, extra);
    ['dias', 'solo', 'hasta'].forEach(k => { if (a[k] === undefined) delete a[k]; });
    if (!repite) { delete a.skipped; delete a.mov; }
    if (appInfo && a.sourceApp === appInfo.id && a.sourceHref) { /* misma app: conserva su enlace al tema */ }
    else if (appInfo) { a.sourceApp = appInfo.id; a.sourceLabel = appInfo.label; a.sourceHref = appInfo.href; }
    else if (!M.esRol(a)) { a.sourceApp = ''; a.sourceLabel = ''; a.sourceHref = ''; }
    borrarAviso(a.id, todayYmd());
  };
  const previa = editingActId && acts.find(x => x.id === editingActId), rut = previa && rutinaDe(previa);
  if (rut) {
    conDeshacer('Rutina actualizada', () => { Object.assign(rut.item, { emoji: data.emoji, title: data.title, start: data.start, dur: data.dur, color: data.color, anytime, steps: data.steps, scene: data.scene, cat: data.cat, remindMin: data.remindMin }); sincronizarAutomaticas(); });
  } else if (previa) {
    conDeshacer('Actividad actualizada', () => poner(previa));
  } else {
    conDeshacer(extra.date === currentDay ? 'Actividad creada' : `Creada para ${fechaDicha(extra.date)}`, () => { const a = { id: uid() }; poner(a); acts.push(a); });
  }
});

$('#cancelAct').onclick = $('#cancelAct2').onclick = () => $('#actDialog').close();

$('#postponeAct').onclick = () => { $('#actDialog').close(); mover(editingActId, currentDay, 'manana'); };
$('#skipToday').onclick = () => { $('#actDialog').close(); mover(editingActId, currentDay, 'omitir'); };

$('#dupAct').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  $('#actDialog').close();
  conDeshacer('Actividad duplicada', () => {
    const copy = { ...a, id: uid(), date: currentDay, repeat: 'none', steps: [...(a.steps || [])] };
    ['skipped', 'mov', 'dias', 'solo', 'hasta', 'sourceKey'].forEach(k => delete copy[k]);
    if (!copy.anytime && copy.start) copy.start = clockFromMinutes((minutesFromTime(copy.start) || 0) + (Number(copy.dur) || 30));
    acts.push(copy);
  });
};

$('#delAct').onclick = async () => {
  const a = acts.find(x => x.id === editingActId), rut = a && rutinaDe(a);
  if (!a) return;
  const hoy = todayYmd(), repite = a.repeat && a.repeat !== 'none' && !(a.hasta && a.hasta < hoy), terminada = !!(a.hasta && a.hasta < hoy);
  if (terminada) {
    if (!await confirmSheet(`«${a.title}» terminó el ${fullDate(a.hasta)}. ¿Borrarla también de Avances?`, { title: 'Borrar del historial', confirmLabel: 'Borrar' })) return;
  } else if (rut) {
    if (!await confirmSheet(`¿Quitar «${a.title}» de la rutina «${rut.tpl.name}»?`, { title: 'Quitar de la rutina', confirmLabel: 'Quitar' })) return;
  } else if (repite && !await confirmSheet(`¿Quitar «${a.title}» de hoy en adelante? Lo que ya hiciste se queda en Avances.`, { title: 'Borrar actividad', confirmLabel: 'Quitar' })) return;
  $('#actDialog').close();
  conDeshacer(repite && !rut ? `«${a.title}» ya no aparecerá` : 'Actividad borrada', () => {
    const viva = acts.find(x => x.id === a.id), r = viva && rutinaDe(viva); // se busca otra vez: con la pregunta abierta pudo releerse todo
    if (!viva) return;
    if (r) { r.tpl.items = r.tpl.items.filter(x => x !== r.item); sincronizarAutomaticas(); }
    else if (repite && viva.date < hoy) viva.hasta = addDays(hoy, -1);
    else acts = acts.filter(x => x.id !== a.id);
  });
};

// Mueve una actividad de un día: 'HH:MM', 'manana', 'omitir' o 'sinhora'. Lo que se repite solo cambia ese día.
function mover(id, ds, a_donde) {
  const a = acts.find(x => x.id === id);
  if (!a) return;
  const repite = a.repeat && a.repeat !== 'none', omitir = () => { a.skipped = [...new Set([...(a.skipped || []), ds])]; };
  if (a_donde === 'omitir') return conDeshacer(`«${a.title}» omitida solo ${cuando(ds) === 'hoy' ? 'hoy' : 'ese día'}`, omitir);
  if (a_donde === 'sinhora') return conDeshacer('Queda sin hora', () => { a.anytime = true; a.start = ''; });
  if (a_donde === 'manana') {
    const sig = addDays(ds, 1), texto = cuando(sig) === 'mañana' ? 'mañana' : `el ${weekdayName(sig)}`;
    return conDeshacer(!repite ? `Movida a ${texto}` : occursOn(a, sig) ? `Ya te toca ${texto}: quité la de este día` : `Movida a ${texto}, solo esta vez`, () => pasarAManana(a, ds));
  }
  conDeshacer(`«${a.title}» a las ${a_donde}`, () => ponerHora(a, ds, a_donde));
}
// Lo de un solo día cambia de fecha; lo que se repite se omite ese día y deja una copia para el siguiente, si no tocaba ya.
function pasarAManana(a, ds) {
  const sig = addDays(ds, 1);
  if (!a.repeat || a.repeat === 'none') { a.date = sig; return; }
  if (!occursOn(a, sig)) {
    const c = { ...a, id: uid(), date: sig, repeat: 'none', steps: [...(a.steps || [])] };
    ['skipped', 'mov', 'dias', 'solo', 'hasta', 'sourceKey'].forEach(k => delete c[k]);
    acts.push(c);
  }
  a.skipped = [...new Set([...(a.skipped || []), ds])];
}
function ponerHora(a, ds, hora) {
  if (a.repeat && a.repeat !== 'none') a.mov = { ...(a.mov || {}), [ds]: hora };
  else { a.start = hora; a.anytime = false; }
  borrarAviso(a.id, ds);
}

// ---------- RoutineDialog ----------
$('#rutinaTargetInput').addEventListener('change', e => {
  if (e.target.value) {
    routineTargetDay = e.target.value;
    renderRutinas();
  }
});

$('#saveDayRoutineBtn').onclick = () => {
  const list = dayActs(routineTargetDay).filter(a => !M.esRol(a));
  if (!list.length) { toast('Este día no tiene actividades'); return; }
  $('#routineDialogDesc').textContent = `Se ${list.length === 1 ? 'guarda la actividad' : `guardan las ${list.length} actividades`} de ${dayTitle(routineTargetDay).toLowerCase()} (${longDate(routineTargetDay)}) para ponerlas en cualquier otro día.`;
  $('#rEmoji').value = '📌';
  $('#rName').value = '';
  $('#routineDialog').showModal();
};

const comoItem = ({ emoji, title, start, dur, color, anytime, steps, scene, cat, remindMin }) => ({
  iid: uid(), emoji, title, start, dur, color: color || DEFAULT_COLOR, anytime: !!anytime, steps: [...(steps || [])], scene: scene || '', cat, remindMin: remindMin ?? 15
});
alEnviar('#routineForm', '#routineDialog', () => {
  const items = dayActs(routineTargetDay).filter(a => !M.esRol(a)).map(comoItem);
  conDeshacer('Rutina guardada', () => { templates.unshift({ id: uid(), emoji: $('#rEmoji').value.trim() || '📌', name: $('#rName').value.trim(), items }); });
});
$('#cancelRoutine').onclick = $('#cancelRoutine2').onclick = () => $('#routineDialog').close();

$('#routinesList').addEventListener('click', e => {
  const app = e.target.closest('[data-apply-routine]');
  if (app) { aplicarRutina(templates.find(x => x.id === app.dataset.applyRoutine), routineTargetDay); return; }
  const ed = e.target.closest('[data-edit-routine]');
  if (ed) abrirRutina(templates.find(x => x.id === ed.dataset.editRoutine));
});
$('#newRoutineBtn').onclick = () => abrirRutina(null);

// ---------- Delegación de eventos en Hoy ----------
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
// Una guardia puesta en el día no se edita como actividad (el rol la vuelve a poner): se abren las opciones de ese día
const editar = id => { const a = acts.find(x => x.id === id); if (a) M.esRol(a) ? abrirDia(a.date) : openActDialog(a); };

$('#nowCard').addEventListener('click', e => {
  const f = e.target.closest('[data-focus]');
  if (f) { openFocus(f.dataset.focus); return; }
  const t = e.target.closest('[data-toggle]');
  if (t) { toggleActivity(t.dataset.toggle); return; }
  const ed = e.target.closest('[data-edit]');
  if (ed) editar(ed.dataset.edit);
});

$('#daySections').addEventListener('click', e => {
  if (e.target.closest('.act-app-link')) return;
  if (e.target.closest('[data-acomodar]')) { abrirAcomodar(); return; }
  if (e.target.closest('[data-ya-lo-hice]')) {
    const ds = currentDay, faltan = M.clasificar(dayActs(ds), { hecha: a => !!marks[markKey(a, ds)], ahora: isToday(ds) ? minutesNow() : 1440, esHoy: true }).vencidas;
    conDeshacer(`${plural(faltan.length, 'marcada como hecha', 'marcadas como hechas')}`, () => faltan.forEach(a => { marks[markKey(a, ds)] = 1; }));
    return;
  }
  const h = e.target.closest('[data-hueco]');
  if (h) { openActDialog(null, { fecha: currentDay, start: h.dataset.hueco, dur: Math.min(60, Number(h.dataset.min)) }); return; }
  const mv = e.target.closest('[data-mover]');
  if (mv) { abrirMover(mv.dataset.mover); return; }
  const f = e.target.closest('[data-focus]');
  if (f) { openFocus(f.dataset.focus); return; }
  const t = e.target.closest('[data-toggle]');
  if (t) { toggleActivity(t.dataset.toggle); return; }
  if (e.target.closest('.step-row')) return;
  const ed = e.target.closest('[data-edit]');
  if (ed) editar(ed.dataset.edit);
});
$('#daySections').addEventListener('toggle', e => { if (e.target.matches && e.target.matches('.hechas')) hechasAbiertas = e.target.open; }, true);

$('#daySections').addEventListener('change', e => {
  const s = e.target.dataset.step;
  if (!s) return;
  const [id, i] = s.split('|');
  const k = `${id}|${currentDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
  renderDay();
});

$('#guardiaBanner').addEventListener('click', e => {
  const tplBtn = e.target.closest('[data-apply-guardia]');
  if (tplBtn) { aplicarRutina(templates.find(x => x.id === tplBtn.dataset.applyGuardia), currentDay); return; }
  if (e.target.closest('[data-poner-rol]')) { abrirRol(); return; }
  if (e.target.closest('[data-ver-rol]')) { switchView('viewGuardias'); return; }
  if (e.target.closest('[data-sin-rol]')) conDeshacer('Sin guardias. Si cambia, está en Guardias', () => { ajustes.sinRol = true; guardarAjustes(); });
});

$('#emptyAddBtn').onclick = () => openActDialog(null);
$('#emptyTplBtn').onclick = () => switchView('viewRutinas');
$('#emptyBienvBtn').onclick = () => abrirBienvenida();
$('#emptyDemoBtn').onclick = () => conDeshacer('Un ejemplo de día: edítalo a tu gusto', () => {
  const t = todayYmd(), x = (emoji, title, start, dur, cat, repeat, steps) => ({ id: uid(), date: t, emoji, title, start, dur, cat, color: M.categoria(cat).color, repeat, anytime: !start, steps, scene: '', remindMin: 15 });
  acts.push(
    x('💧', 'Tomar 2 L de agua', '', 15, 'comida', 'daily', ['Vaso al despertar', 'Botella llena en la tarde']),
    x('☀️', 'Rutina de mañana', '06:30', 30, 'personal', 'daily', ['Agua', 'Ducha', 'Desayunar']),
    x('🏥', 'Pase de visita', '07:30', 120, 'hospital', 'weekdays', []),
    x('💪', 'Gym', '18:30', 60, 'ejercicio', 'none', []),
    x('📚', 'Estudiar', '20:00', 60, 'estudio', 'weekdays', ['Repasar tema', 'Preguntas']),
    x('🌙', 'Desconectar', '22:00', 30, 'descanso', 'daily', ['Teléfono a cargar lejos', 'Leer 10 min'])
  );
});

// ---------- Navegación ----------
function renderActiveView() {
  if (activeView === 'viewDay') renderDay();
  else if (activeView === 'viewSemana') renderSemana();
  else if (activeView === 'viewGuardias') renderGuardias();
  else if (activeView === 'viewRutinas') renderRutinas();
  else renderHistorial();
}

function switchView(next) {
  if (typeof iniciarVistas !== 'function') return; // vistas.js todavía no llega (primera visita con mala señal)
  if (next === 'viewSemana' && activeView !== next) semanaLunes = startOfWeek(currentDay);
  if (next === 'viewRutinas' && activeView !== next) routineTargetDay = currentDay < todayYmd() ? todayYmd() : currentDay;
  activeView = next;
  document.querySelectorAll('.dock-tab').forEach(b => { const on = b.dataset.view === next; b.classList.toggle('active', on); if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
  document.querySelectorAll('.view').forEach(v => v.classList.toggle('active', v.id === next));
  renderActiveView();
  window.scrollTo({ top: 0, behavior: 'instant' });
}

document.querySelectorAll('.dock-tab').forEach(btn => {
  btn.onclick = () => {
    if (btn.dataset.view === 'viewDay' && activeView === 'viewDay') currentDay = todayYmd(); // tocar Hoy estando en otro día regresa a hoy
    switchView(btn.dataset.view);
  };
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

$('#fab').onclick = () => openActDialog(null, activeView === 'viewSemana' ? { fecha: semanaLunes > todayYmd() ? semanaLunes : todayYmd() } : {});

// Cerrar diálogos tocando fuera o con sus botones
document.querySelectorAll('dialog').forEach(dlg => {
  dlg.addEventListener('click', e => { if (e.target === dlg || e.target.closest('[data-cerrar]')) dlg.close(); });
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

// Enlaces directos: #semana, #guardias, #rutinas, #avances, #dia=2026-12-25 y #nueva=texto (llena la hoja; guardar siempre lo decide el médico)
function abrirEnlace() {
  let h = '';
  try { h = decodeURIComponent(location.hash.slice(1)); } catch { return; }
  if (!h) return;
  history.replaceState(null, '', location.pathname + location.search);
  const vista = { semana: 'viewSemana', guardias: 'viewGuardias', rutinas: 'viewRutinas', avances: 'viewHistorial' }[h];
  if (vista) switchView(vista);
  else if (/^dia=\d{4}-\d{2}-\d{2}$/.test(h)) { currentDay = h.slice(4); switchView('viewDay'); }
  else if (/^nueva(=|$)/.test(h) && !document.querySelector('dialog[open]')) openActDialog(null, { texto: h.slice(6, 206) });
}
window.addEventListener('hashchange', abrirEnlace);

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

let diaVisto = todayYmd();
function tick() {
  checkRemindersFor(new Date()).forEach(ev => notify(ev.title, ev.body, ev.act.sourceHref || './'));
  const libre = !document.querySelector('dialog[open]') && !focusActId;
  if (diaVisto !== todayYmd() && libre) { // pasó la medianoche con Ritmo abierto
    if (currentDay === diaVisto) currentDay = todayYmd();
    diaVisto = todayYmd();
    sincronizarGuardiasEnDia();
    renderActiveView();
  } else if (activeView === 'viewDay' && isToday(currentDay) && libre) {
    renderDay();
  }
}

// Otra pestaña o app cambió los datos (un recordatorio desde MG, el rol desde TyO): se leen de nuevo, para no pisarlos al guardar.
function recargar() {
  leerEstado();
  sincronizarGuardiasEnDia();
  initTheme();
  if (!document.querySelector('dialog[open]') && !focusActId) renderActiveView();
}
window.addEventListener('storage', e => { if (!e.key || /^(ra_v1_ritmo_|ra_v1_rol$|tyo_rol_v60$|ra_v1_theme$)/.test(e.key)) recargar(); });
window.addEventListener('pageshow', e => { if (e.persisted) recargar(); });

// ---------- Autodiagnóstico (aparte en selftest.js: se carga al pulsar «Ejecutar») ----------
window.RITMO_SELF_TEST = async () => {
  if (!window.RITMO_PRUEBAS) await new Promise((ok, mal) => { const s = document.createElement('script'); s.src = `selftest.js?v=${RITMO_CFG.version}`; s.onload = ok; s.onerror = () => mal(new Error('No se pudo cargar selftest.js')); document.head.appendChild(s); });
  return window.RITMO_PRUEBAS();
};
$('#btn-run-selftest').addEventListener('click', async () => {
  const out = $('#selftest-output');
  out.innerHTML = '<div class="alert">Ejecutando…</div>';
  let results;
  try { results = await window.RITMO_SELF_TEST(); } catch (e) { out.innerHTML = `<div class="alert danger">${esc(e.message)}</div>`; return; }
  const ok = results.filter(r => r.pass).length;
  const fails = results.filter(r => !r.pass).map(r => r.name);
  out.innerHTML = fails.length === 0
    ? '<div class="alert ok"><strong>✅ ' + ok + '/' + results.length + ' pruebas aprobadas.</strong> Autodiagnóstico de Ritmo íntegro.</div>'
    : '<div class="alert danger"><strong>' + ok + '/' + results.length + ' aprobadas.</strong> Fallos: ' + esc(fails.join('; ')) + '</div>';
});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
initTheme();
sincronizarAutomaticas();
sincronizarGuardiasEnDia();
renderActiveView();

// Lo que falta del arranque; lo llama vistas.js al final
function terminarArranque() {
  iniciarVistas();
  abrirEnlace();
  tick();
  setInterval(tick, 15000);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { contarEnfoque(); return; }
    if (focusRunning) pantallaEncendida(true);
    recargar(); // mientras tanto otra app pudo guardar algo
    tick();
  });
}
