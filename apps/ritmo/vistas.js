// Ritmo v2.0 — Semana, Guardias, Avances, Ajustes y las hojas. Se carga después de app.js, usa su estado (acts, marks, ajustes…)
// y al final termina el arranque: conecta los botones, abre el enlace directo y echa a andar el reloj.

// ---------- TAB 2: SEMANA ----------
let semanaLunes = null;
const TIRA = [300, 1440]; // la tira del día va de 5:00 a 24:00
const enTira = min => Math.max(0, Math.min(100, ((min - TIRA[0]) / (TIRA[1] - TIRA[0])) * 100)).toFixed(2);

function barraHoras(porCat, vacio) {
  const filas = M.CATEGORIAS.map(c => ({ ...c, min: porCat[c.id] || 0 })).filter(c => c.min).sort((a, b) => b.min - a.min);
  const total = filas.reduce((s, c) => s + c.min, 0);
  if (!total) return `<p class="horas-vacio">${vacio}</p>`;
  return `<div class="horas-barra" aria-hidden="true">${filas.map(c => `<i style="width:${((c.min / total) * 100).toFixed(2)}%;background:${c.color}"></i>`).join('')}</div>
    <ul class="horas-lista">${filas.map(c => `<li><i style="background:${c.color}" aria-hidden="true"></i><span>${c.nombre}</span><b>${M.horas(c.min)}</b></li>`).join('')}</ul>`;
}

function renderSemana() {
  renderHeader(0, 0);
  if (!semanaLunes) semanaLunes = startOfWeek(currentDay);
  const fin = addDays(semanaLunes, 6), esta = semanaLunes === startOfWeek(todayYmd());
  $('#semHoy').classList.toggle('hidden', esta);
  $('#semTitulo').textContent = `${monthName(semanaLunes) === monthName(fin) ? parseYmd(semanaLunes).getDate() : fullDate(semanaLunes)} al ${fullDate(fin)}`;

  const suma = {};
  let nGuardias = 0;
  $('#semDias').innerHTML = `<div class="sem-eje" aria-hidden="true">${[6, 12, 18, 24].map(h => `<span style="left:${enTira(h * 60)}%">${h}</span>`).join('')}</div>` + Array.from({ length: 7 }, (_, i) => {
    const ds = addDays(semanaLunes, i), occ = dayActs(ds), tramos = tramosDe(ds), por = M.minutosPorCategoria(occ, tramos);
    const visibles = occ.filter(a => !M.esRol(a)), hechas = visibles.filter(a => marks[markKey(a, ds)]).length;
    const total = Object.values(por).reduce((s, x) => s + x, 0), tipo = tipoDia(ds), vac = RAR && RAR.vacacionDe(ds);
    M.sumar(suma, por);
    if (tipo === 'guardia') nGuardias++;
    const chip = tipo === 'guardia' ? '<em class="chip-dia g">Guardia</em>' : tipo === 'posguardia' ? '<em class="chip-dia p">Posguardia</em>' : vac ? '<em class="chip-dia v">Vacaciones</em>' : '';
    const nombres = visibles.filter(a => a.start || visibles.length < 4).slice(0, 3).map(a => `${esc(a.emoji)} ${esc(a.title)}`);
    return `<button type="button" class="surface tap sem-dia ${isToday(ds) ? 'hoy' : ''}" data-ir-dia="${ds}" aria-label="${esc(etiquetaDia(ds, visibles.length))}${total ? `, ${M.horas(total)}` : ''}">
      <span class="sem-fecha"><b>${dowLetter(ds)}</b><span>${parseYmd(ds).getDate()}</span></span>
      <span class="sem-cuerpo">
        <span class="sem-tira">
          ${tramos.map(([a, b]) => (b > TIRA[0] ? `<i class="t-guardia" style="left:${enTira(a)}%;width:${(enTira(b) - enTira(a)).toFixed(2)}%"></i>` : '')).join('')}
          ${visibles.map(a => { const x = M.intervalo(a); return x && x[1] > TIRA[0] && x[0] < TIRA[1] ? `<i class="${marks[markKey(a, ds)] ? 'ya' : ''}" style="left:${enTira(x[0])}%;width:${Math.max(1.4, enTira(x[1]) - enTira(x[0])).toFixed(2)}%;background:${esc(a.color || DEFAULT_COLOR)}"></i>` : ''; }).join('')}
          ${isToday(ds) ? `<i class="t-ahora" style="left:${enTira(minutesNow())}%"></i>` : ''}
        </span>
        <span class="sem-lista">${chip}${nombres.length ? nombres.join(' · ') + (visibles.length > 3 ? ` · +${visibles.length - 3}` : '') : chip ? '' : 'Libre'}</span>
      </span>
      <span class="sem-total"><b>${total ? M.horas(total) : '–'}</b>${visibles.length ? `<small>${hechas}/${visibles.length}</small>` : ''}</span>
    </button>`;
  }).join('');
  $('#semResumen').innerHTML = `<div class="section-head"><h2 class="eyebrow">En qué se va ${esta ? 'tu semana' : 'esa semana'}</h2>${nGuardias ? `<span class="section-count">${plural(nGuardias, 'guardia', 'guardias')}</span>` : ''}</div>` +
    barraHoras(suma, 'Nada planeado todavía. Toca un día o el botón + para empezar.');
}

// ---------- TAB 3: GUARDIAS ----------
let monthCursor = null; // YYYY-MM
const cadaTexto = n => (n === 1 ? 'Todos los días' : n === 7 ? 'Una por semana' : `Cada ${n} días`);
const letrasRol = n => (n >= 2 && n <= 7 ? 'ABCDEFG'.slice(0, n) : '');
const nombreRol = n => (letrasRol(n) ? `Guardia ${letrasRol(n)}` : 'Guardia');
const horarioTexto = g => `${g.ent} a ${g.sal}${g.sig ? ' del día siguiente' : ''}`;
const enlaceTyo = '<a class="btn-soft sm" href="../tyo/">Abrir TyO Assist</a>';

function renderRolProxima() {
  const el = $('#rolProxima'), m = rolModelo(), hoy = todayYmd(), gs = getGuardiaStatus(hoy), curso = guardiaEnCurso();
  if (!m.guardias.length) {
    el.innerHTML = `<div class="empty-card rol-vacio"><h2>Pon tu rol una vez</h2><p>Elige cada cuántos días te toca y Ritmo marca tus guardias, posguardias y días libres todo el año.</p><div class="empty-actions"><button type="button" class="btn-primary sm" data-rol-nuevo>Poner mi rol</button><button type="button" class="btn-soft sm" data-vac-nueva>Agregar vacaciones</button></div></div>`;
    return;
  }
  let sello = 'Próxima', titulo = 'Sin guardias próximas', sub = '', barra = '';
  if (curso) {
    sello = '<i class="now-live-dot"></i>En guardia';
    titulo = `Sales ${curso.sale} a las ${curso.g.sal}`;
    sub = `${esc(curso.g.nombre)} · te ${curso.resta < 120 && curso.resta >= 60 ? 'queda' : 'quedan'} ${formatDuration(curso.resta)}`;
    barra = `<div class="now-bar"><i style="width:${(curso.avance * 100).toFixed(1)}%"></i></div>`;
  } else if (gs.nextDate) {
    const g = guardiasDe(gs.nextDate)[0] || m.guardias[0];
    titulo = gs.daysUntil <= 1 ? `${mayus(cuando(gs.nextDate))}, ${weekdayName(gs.nextDate)} ${parseYmd(gs.nextDate).getDate()}` : mayus(`${weekdayName(gs.nextDate)} ${fullDate(gs.nextDate)}`);
    sub = `${gs.daysUntil > 1 ? `${mayus(cuando(gs.nextDate))} · ` : ''}${esc(g.nombre)} · ${horarioTexto(g)}`;
    if (gs.vacaciones) sello = `Vacaciones hasta el ${esc(longDate(gs.vacaciones.hasta))} · Próxima`;
  }
  el.innerHTML = `<div class="now-card rol-hero ${curso ? 'curso' : ''}"><div class="now-blob-1" aria-hidden="true"></div><div class="now-blob-2" aria-hidden="true"></div><div class="now-content">
    <div class="now-top"><span class="now-badge">${sello}</span></div>
    <div class="rol-hero-t">${titulo}</div><div class="now-meta">${sub}</div>${barra}</div></div>`;
}

function renderMonthCalendar(ym) {
  monthCursor = ym || monthCursor || todayYmd().slice(0, 7);
  const [yr, mo] = monthCursor.split('-').map(Number);
  const first = new Date(yr, mo - 1, 1);
  const lastDay = new Date(yr, mo, 0).getDate();
  const lead = (first.getDay() + 6) % 7;
  $('#monthTitle').textContent = mayus(`${NOMBRES_MES[mo - 1]} de ${yr}`);
  let cells = '<div class="m-cell blank" aria-hidden="true"></div>'.repeat(lead), n = 0, min = 0, finde = 0;
  for (let d = 1; d <= lastDay; d++) {
    const ds = `${yr}-${pad(mo)}-${pad(d)}`, gu = guardiasDe(ds), tipo = tipoDia(ds), vac = RAR && RAR.vacacionDe(ds), cuantas = dayActs(ds).filter(a => !M.esRol(a)).length;
    gu.forEach(g => { n++; min += RAR.durGuardia(g); if ([0, 6].includes(parseYmd(ds).getDay())) finde++; });
    const cls = [isToday(ds) ? 'is-today' : '', tipo === 'guardia' ? 'is-guardia' : tipo === 'posguardia' ? 'is-posguardia' : vac ? 'is-vacaciones' : ''].join(' ');
    cells += `<button type="button" class="m-cell ${cls}" data-pick-day="${ds}" aria-label="${esc(etiquetaDia(ds, cuantas))}"><span>${d}</span><span class="m-tags">${tipo === 'guardia' ? '<span class="m-g">G</span>' : tipo === 'posguardia' ? '<span class="m-g">P</span>' : ''}${cuantas ? '<span class="m-dot"></span>' : ''}</span></button>`;
  }
  $('#monthGrid').innerHTML = cells;
  $('#monthCuenta').innerHTML = n ? `<b>${plural(n, 'guardia', 'guardias')}</b> · ${Math.round(min / 60)} h${finde ? ` · ${finde} en fin de semana` : ''}` : rolModelo().guardias.length ? 'Sin guardias este mes.' : 'Toca un día para ver qué tienes.';
}

function renderRolLista() {
  const m = rolModelo(), deTyo = m.fuente === 'tyo', hoy = todayYmd(), rol = m.guardias.filter(g => !g.hasta); // sin la de una rotación que termina hoy
  const partes = [];
  if (rol.length) {
    partes.push(`<div class="surface rol-card"><div class="section-head"><h2 class="eyebrow">Tu rol</h2>${deTyo ? '<span class="section-count">De TyO Assist</span>' : ''}</div>
      ${rol.map(g => { const txt = `<span class="rol-fila-t"><b>${esc(g.nombre)}</b><small>${cadaTexto(g.n)} · ${horarioTexto(g)}</small></span>`; return deTyo ? `<div class="rol-fila">${txt}</div>` : `<button type="button" class="rol-fila" data-rol-editar="${esc(g.id)}" aria-label="Editar ${esc(g.nombre)}">${txt}${ICONS.right}</button>`; }).join('')}
      ${deTyo ? `<p class="rol-nota">Lo capturaste en TyO Assist y aquí se lee tal cual, con sus vacaciones y cambios. Para modificarlo, ábrelo ahí.</p><div class="rol-btns">${enlaceTyo}${m.hayRa ? '<button type="button" class="btn-soft sm" data-fuente="ra">Usar el de las otras apps</button>' : '<button type="button" class="btn-soft sm" data-rol-nuevo>Usar otro rol en Ritmo</button>'}</div>` :
        `<div class="rol-btns"><button type="button" class="btn-soft sm" data-rol-otra>Agregar otra guardia</button>${m.hayTyo ? '<button type="button" class="btn-soft sm" data-fuente="tyo">Usar mi rol de TyO</button>' : ''}</div>`}
      <label class="switch-row rol-switch"><span><span class="switch-title">Ponerlas en mi día</span><span class="switch-sub">Con aviso 1 hora antes</span></span><span class="switch"><input id="rolEnDia" type="checkbox" ${(ajustes.guardiasEnDia ?? acts.some(a => M.esRol(a) && a.date >= hoy)) ? 'checked' : ''}><span class="switch-track"></span></span></label>
    </div>`);
  }
  const vac = m.vacaciones.filter(v => v.hasta >= hoy).sort((a, b) => (a.desde < b.desde ? -1 : 1));
  const cam = m.cambios.filter(c => c.fecha >= hoy).sort((a, b) => (a.fecha < b.fecha ? -1 : 1));
  if (m.guardias.length || vac.length) {
    const quitar = (tipo, id, que) => (deTyo ? '' : `<button type="button" class="trash-btn" data-quitar-${tipo}="${esc(id)}" aria-label="Quitar ${esc(que)}">${ICONS.trash}</button>`);
    partes.push(`<div class="surface rol-card"><div class="section-head"><h2 class="eyebrow">Vacaciones y cambios</h2></div>
      ${vac.map(v => { const q = `${longDate(v.desde)} al ${longDate(v.hasta)}`; return `<div class="rol-fila"><span class="rol-ico" aria-hidden="true">🌴</span><span class="rol-fila-t"><b>${esc(q)}</b><small>${esc(v.nota || 'Vacaciones')}</small></span>${quitar('vac', v.id, `vacaciones del ${q}`)}</div>`; }).join('')}
      ${cam.map(c => { const g = m.guardias.find(x => x.id === c.gid), q = mayus(`${weekdayName(c.fecha)} ${longDate(c.fecha)}`); return g ? `<div class="rol-fila"><span class="rol-ico" aria-hidden="true">${c.tipo === 'agregar' ? '➕' : '🔁'}</span><span class="rol-fila-t"><b>${esc(q)}</b><small>${c.tipo === 'agregar' ? 'Cubres' : 'No vas a'} ${esc(g.nombre)}</small></span>${quitar('cambio', c.id, `cambio del ${q}`)}</div>` : ''; }).join('')}
      ${vac.length || cam.length ? '' : '<p class="rol-nota">Si cambias o cubres una guardia, toca ese día en el calendario.</p>'}
      ${deTyo ? '' : '<div class="rol-btns"><button type="button" class="btn-soft sm" data-vac-nueva>Agregar vacaciones</button></div>'}
    </div>`);
  }
  if (m.guardias.length) partes.push('<div class="rol-btns rol-acciones"><button type="button" class="btn-soft sm" data-compartir>Compartir este mes</button><button type="button" class="btn-soft sm" data-rol-ics>Pasar a mi calendario</button></div>');
  $('#rolLista').innerHTML = partes.join('');
}

function renderGuardias() {
  renderHeader(0, 0);
  renderRolProxima();
  renderMonthCalendar();
  renderRolLista();
}

// Después de cambiar rol, vacaciones o cambios: se guarda, se rehacen las guardias del día y se repinta, con Deshacer.
function cambiarGuardias(msg, fn) {
  conDeshacer(msg, () => {
    fn();
    guardarGuardias();
    if (ajustes.guardiasEnDia === undefined && acts.some(a => M.esRol(a) && a.date >= todayYmd())) { ajustes.guardiasEnDia = true; guardarAjustes(); } // ya las tenía puestas desde v1.4: se mantienen al día
    sincronizarGuardiasEnDia();
  });
}

// Hoja del rol. `id`: 'ra' (el que comparten las apps), el de otra guardia, '' (primera vez) o 'otra'
let rolEditando = '';
const sinNucleo = () => { if (!RAR) toast('Cierra Ritmo y ábrelo otra vez con internet'); return !RAR; };
function abrirRol(id) {
  if (sinNucleo()) return;
  const m = rolModelo(), g = id && id !== 'otra' ? m.guardias.find(x => x.id === id) : null;
  rolEditando = id || 'ra';
  const n = g ? g.n : 4, hoy = todayYmd();
  $('#rolDialogTitle').textContent = id === 'otra' ? 'Otra guardia' : g ? 'Editar mi rol' : 'Tu rol de guardias';
  $('#rolDesc').textContent = rolEditando === 'ra' ? 'Se queda en este teléfono y lo comparten todas tus especialidades.' : 'Para otro hospital u otro turno. Se queda en Ritmo.';
  $('#rolCada').value = n;
  let prox = g ? g.inicio : ''; // la primera vez hay que elegirla: con «hoy» puesto era fácil dejar mal todo el rol
  if (g) while (prox < hoy) prox = addDays(prox, n);
  $('#rolInicio').value = prox;
  $('#rolInicio').dataset.mostrada = prox;
  $('#rolEnt').value = g ? g.ent : '07:00';
  $('#rolSal').value = g ? g.sal : '07:00';
  $('#rolSig').checked = g ? g.sig : true;
  $('#rolNombre').value = g && g.nombre !== nombreRol(n) && g.nombre !== 'Guardia' ? g.nombre : '';
  $('#rolQuitar').classList.toggle('hidden', !g);
  pintarRol();
  $('#rolDialog').showModal();
  $('#rolDialog').scrollTop = 0;
}
const leerRol = () => {
  const ent = $('#rolEnt').value || '07:00', sal = $('#rolSal').value || '07:00', antes = minutesFromTime(sal) <= minutesFromTime(ent); // salir más temprano que la entrada solo puede ser al otro día
  return { n: Math.min(30, Math.max(2, Math.round(Number($('#rolCada').value)) || 4)), inicio: $('#rolInicio').value, ent, sal, antes, sig: antes || $('#rolSig').checked, nombre: $('#rolNombre').value.trim() };
};
function pintarRol() {
  const r = leerRol();
  marcarChips('#rolCadaChips', 'cada', [String(r.n)]);
  document.querySelectorAll('#rolHorarios [data-ent]').forEach(b => { const on = b.dataset.ent === r.ent && b.dataset.sal === r.sal && (b.dataset.sig === '1') === r.sig; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  $('#rolSigWrap').classList.toggle('hidden', r.antes);
  $('#rolSigSub').textContent = `Son ${formatDuration(RAR.durGuardia(r))}`;
  $('#rolNombre').placeholder = nombreRol(r.n);
  $('#rolVista').innerHTML = r.inicio ? `Te tocan: <b>${[0, 1, 2, 3].map(i => esc(RAR.fechaCorta(addDays(r.inicio, i * r.n)))).join(', ')}</b>… · ${horarioTexto(r)}` : '';
}
// Escribe el rol que comparten las especialidades sin perder lo que otra app haya guardado ahí. cada/inicio son los canónicos; los
// alias van para las apps que los leen así (CLAUDE.md). `ritmo_turno` dice si se sale el mismo día (+0) o al siguiente (+1); `turno`
// a secas es la etiqueta de Psiq y no se toca.
function escribirRol({ nombre, n, inicio, ent, sal, sig }) {
  let raw = null;
  try { raw = JSON.parse(localStorage.getItem('ra_v1_rol') || 'null'); } catch {}
  const horario = `${ent} - ${sal}`;
  localStorage.setItem('ra_v1_rol', JSON.stringify({ ...(raw && typeof raw === 'object' && !Array.isArray(raw) ? raw : {}), nombre, cada: n, inicio, horario, ritmo_turno: `${horario} +${sig ? 1 : 0}`, pattern: n, anchor: inicio, freq: n, start: inicio }));
}
// Al cambiar de rotación o de horario, el rol anterior termina en `hasta` y sus guardias pasadas se quedan en el calendario y en Avances.
// Lo que ya se había archivado de ese mismo rol se recorta a la misma fecha: un día nunca cuenta dos veces.
function archivarRol(g, hasta) {
  if (!g) return;
  guardias.guardias = guardias.guardias.map(x => (x.de === g.id && x.hasta > hasta ? { ...x, hasta } : x)).filter(x => !x.hasta || x.inicio <= x.hasta);
  if (g.inicio > hasta) return;
  const h = { id: 'h' + uid(), de: g.id, nombre: g.nombre, n: g.n, inicio: g.inicio, ent: g.ent, sal: g.sal, sig: g.sig, hasta };
  guardias.guardias = [...guardias.guardias, h];
  guardias.cambios = guardias.cambios.map(c => (c.gid === g.id && c.fecha <= hasta ? { ...c, gid: h.id } : c));
}
function guardarRol() {
  const r = leerRol(), previa = rolModelo().guardias.find(g => g.id === rolEditando), hoy = todayYmd(), ayer = addDays(hoy, -1);
  const igual = previa && previa.n === r.n && previa.ent === r.ent && previa.sal === r.sal && previa.sig === r.sig && $('#rolInicio').value === $('#rolInicio').dataset.mostrada;
  const g = { id: previa ? previa.id : 'g' + uid(), nombre: r.nombre || nombreRol(r.n), n: r.n, inicio: igual ? previa.inicio : r.inicio, ent: r.ent, sal: r.sal, sig: r.sig };
  cambiarGuardias('Rol guardado', () => {
    // Si hoy está de guardia con el rol anterior, la de hoy se queda
    if (!igual) archivarRol(previa, r.inicio <= hoy ? addDays(r.inicio, -1) : previa && guardiasDe(hoy).some(x => x.id === previa.id) ? hoy : ayer);
    if (rolEditando === 'ra') {
      escribirRol(g);
      if (rolModelo().fuente === 'tyo') store.set('rol_fuente', 'ra');
    } else guardias.guardias = previa ? guardias.guardias.map(x => (x.id === previa.id ? g : x)) : [...guardias.guardias, g];
    ajustes.sinRol = false;
    ajustes.guardiasEnDia = ajustes.guardiasEnDia ?? true;
    guardarAjustes();
  });
}

// Hoja de un día del calendario
const opcionHTML = (dato, ico, titulo, sub) => `<button type="button" class="opcion" ${dato}><span class="rol-ico" aria-hidden="true">${ico}</span><span class="rol-fila-t"><b>${titulo}</b>${sub ? `<small>${sub}</small>` : ''}</span></button>`;
function abrirDia(ds) {
  const m = rolModelo(), hoy = guardiasDe(ds), vac = RAR && RAR.vacacionDe(ds), occ = dayActs(ds).filter(a => !M.esRol(a)), editable = m.fuente !== 'tyo', op = [];
  const cambio = g => guardias.cambios.find(c => c.fecha === ds && c.gid === g.id);
  $('#diaDialogTitle').textContent = mayus(`${weekdayName(ds)} ${fullDate(ds)}`);
  $('#diaDesc').innerHTML = [hoy.length ? hoy.map(g => `<b>${esc(g.nombre)}</b> · ${horarioTexto(g)}`).join('<br>') : tipoDia(ds) === 'posguardia' ? '<b>Posguardia</b>' : vac ? `<b>Vacaciones</b> del ${esc(longDate(vac.desde))} al ${esc(longDate(vac.hasta))}` : 'Sin guardia', occ.length ? occ.slice(0, 5).map(a => `${esc(a.emoji)} ${esc(a.title)}${a.start ? ` · ${esc(a.start)}` : ''}`).join('<br>') + (occ.length > 5 ? `<br>y ${occ.length - 5} más` : '') : ''].filter(Boolean).join('<br>');
  op.push(opcionHTML(`data-ver="${ds}"`, '📅', 'Abrir este día', occ.length ? plural(occ.length, 'actividad', 'actividades') : 'Agregar o ver actividades'));
  if (editable) {
    m.guardias.forEach(g => {
      const c = cambio(g), toca = hoy.some(x => x.id === g.id), uno = m.guardias.length === 1, cual = uno ? '' : ` · ${esc(g.nombre)}`;
      if (toca && c) op.push(opcionHTML(`data-cambio="${esc(g.id)}" data-tipo=""`, '↩️', `Ya no la cubro${cual}`, 'Quita la guardia que agregaste'));
      else if (toca) op.push(opcionHTML(`data-cambio="${esc(g.id)}" data-tipo="quitar"`, '🔁', `No voy a esta guardia${cual}`, 'La cambié o tengo permiso'));
      else if (c && c.tipo === 'quitar') op.push(opcionHTML(`data-cambio="${esc(g.id)}" data-tipo=""`, '↩️', `Sí voy a esta guardia${cual}`, 'Regresa la que habías quitado'));
      else if (vac && ds >= g.inicio && diasEntre(g.inicio, ds) % g.n === 0) op.push(`<p class="rol-nota">${esc(g.nombre)} te tocaba este día y está suspendida por tus vacaciones.</p>`);
      else op.push(opcionHTML(`data-cambio="${esc(g.id)}" data-tipo="agregar"`, '➕', `Cubro guardia este día${cual}`, horarioTexto(g)));
    });
    if (vac) op.push(opcionHTML(`data-sin-vac="${esc(vac.id)}"`, '🌴', 'Quitar estas vacaciones', ''));
    else op.push(opcionHTML(`data-vac-desde="${ds}"`, '🌴', 'Vacaciones desde este día', ''));
  } else op.push(`<p class="rol-nota">Tu rol viene de TyO Assist: los cambios y vacaciones se hacen ahí.</p>${enlaceTyo}`);
  $('#diaOpciones').innerHTML = op.join('');
  $('#diaDialog').dataset.dia = ds;
  $('#diaDialog').showModal();
}
function alElegirDia(e) {
  const b = e.target.closest('button'), ds = $('#diaDialog').dataset.dia;
  if (!b) return;
  $('#diaDialog').close();
  if (b.dataset.ver) { currentDay = b.dataset.ver; switchView('viewDay'); return; }
  if (b.dataset.vacDesde) { abrirVacaciones(b.dataset.vacDesde); return; }
  if (b.dataset.sinVac) { quitarVacaciones(b.dataset.sinVac); return; }
  if (b.dataset.cambio !== undefined) {
    const tipo = b.dataset.tipo, dia = `${weekdayName(ds)} ${longDate(ds)}`;
    cambiarGuardias(tipo === 'agregar' ? `Guardia agregada: ${dia}` : tipo === 'quitar' ? `Sin guardia el ${dia}` : `Listo: ${dia} queda como en tu rol`, () => {
      guardias.cambios = guardias.cambios.filter(c => !(c.fecha === ds && c.gid === b.dataset.cambio));
      if (tipo) guardias.cambios.push({ id: uid(), fecha: ds, gid: b.dataset.cambio, tipo });
    });
  }
}

function abrirVacaciones(desde) {
  $('#vacDesde').value = desde || todayYmd();
  $('#vacHasta').value = addDays($('#vacDesde').value, 6);
  $('#vacNota').value = '';
  $('#vacDialog').showModal();
}
function guardarVacaciones() {
  const [a, b] = [$('#vacDesde').value, $('#vacHasta').value].sort(); // si las fechas van al revés, se acomodan
  cambiarGuardias(`Vacaciones del ${longDate(a)} al ${longDate(b)}`, () => { guardias.vacaciones.push({ id: uid(), desde: a, hasta: b, nota: $('#vacNota').value.trim() }); });
}
const quitarVacaciones = id => cambiarGuardias('Vacaciones quitadas', () => { guardias.vacaciones = guardias.vacaciones.filter(v => v.id !== id); });

// Texto del mes para compartir: solo fechas y horario
function textoGuardias(ym) {
  const [yr, mo] = ym.split('-').map(Number), n = new Date(yr, mo, 0).getDate(), por = new Map(), vac = [];
  for (let d = 1; d <= n; d++) {
    const ds = `${ym}-${pad(d)}`;
    guardiasDe(ds).forEach(g => por.set(g.id, { g, dias: [...(por.get(g.id) || { dias: [] }).dias, `${RAR.fechaCorta(ds).split(' ')[0]} ${d}`] }));
    if (RAR.vacacionDe(ds)) vac.push(d);
  }
  return [`Mis guardias de ${NOMBRES_MES[mo - 1]} de ${yr}`, ...[...por.values()].map(({ g, dias }) => `${por.size > 1 ? `${g.nombre}: ` : ''}${dias.join(', ')} (${horarioTexto(g)})`), por.size ? '' : 'Sin guardias', vac.length ? `Vacaciones: del ${vac[0]} al ${vac[vac.length - 1]}` : ''].filter(Boolean).join('\n');
}
async function compartirMes() {
  const texto = textoGuardias(monthCursor);
  try {
    if (navigator.share) { await navigator.share({ text: texto }); return; }
    await navigator.clipboard.writeText(texto);
    toast('Copiado: pégalo donde quieras');
  } catch (e) { if (!e || e.name !== 'AbortError') toast('No se pudo compartir'); }
}
function guardiasIcs() {
  const evs = [], hoy = todayYmd();
  for (let i = 0; i < 180; i++) { const ds = addDays(hoy, i); guardiasDe(ds).forEach(g => evs.push({ date: ds, start: g.ent, dur: RAR.durGuardia(g), emoji: '🏥', title: RAR.tituloGuardia(g.nombre), remindMin: 60, sourceLabel: 'Rol de guardias', sourceKey: `rolics:${g.id}` })); }
  if (!evs.length) { toast('No hay guardias próximas'); return; }
  RAR.downloadICS(evs, 'mis-guardias.ics', 'Mis guardias');
  toast(`${plural(evs.length, 'guardia', 'guardias')} de los próximos 6 meses`);
}

// ---------- TAB 5: AVANCES ----------
const resumenDia = ds => {
  const l = dayActs(ds).filter(a => !M.esRol(a));
  return { total: l.length, hechas: l.filter(a => marks[markKey(a, ds)]).length, tipo: tipoDia(ds) };
};
function renderHistorial() {
  renderHeader(0, 0);
  const today = todayYmd();
  const WINDOW_DAYS = 28;
  const memo = new Map(), dia = ds => { if (!memo.has(ds)) memo.set(ds, resumenDia(ds)); return memo.get(ds); };

  let total = 0, done = 0, enf = 0;
  const horasCat = {};
  for (let i = 0; i < WINDOW_DAYS; i++) {
    const ds = addDays(today, -i), d = dia(ds), hoyAbierto = i === 0;
    total += hoyAbierto ? d.hechas : d.total; // lo que falta de hoy todavía no cuenta en contra
    done += d.hechas;
    M.sumar(horasCat, M.minutosPorCategoria(dayActs(ds).filter(a => marks[markKey(a, ds)]), []));
    if (i < 7) enf += Object.values(enfoque[ds] || {}).reduce((s, x) => s + x, 0);
  }

  $('#statsGrid').innerHTML = [
    { label: 'Cumplido', value: total ? `${Math.round((done / total) * 100)}%` : '–', nota: '4 semanas' },
    { label: 'Días seguidos', value: `${M.diasSeguidos(dia, today)}`, nota: 'con 60 % o más' },
    { label: 'Enfoque', value: enf ? M.horas(enf / 60) : '0 h', nota: '7 días' }
  ].map(s => `<div class="surface stat-card">
    <div class="stat-value">${s.value}</div>
    <div class="stat-label">${s.label}</div>
    <div class="stat-nota">${s.nota}</div>
  </div>`).join('');

  const hab = M.habitos(acts.filter(a => !a.hasta || a.hasta >= today), { toca: occursOn, hecha: (a, ds) => marks[markKey(a, ds)], hoy: today, dias: WINDOW_DAYS })
    .sort((a, b) => (b.pct ?? -1) - (a.pct ?? -1) || b.racha - a.racha);
  $('#habitosList').innerHTML = hab.length ? hab.map(h => `<button type="button" class="habito" data-habito="${esc(h.id)}" style="--c:${esc(h.act.color || DEFAULT_COLOR)}" aria-label="${esc(h.act.title)}: ${h.hechas} de ${h.total}, racha de ${h.racha}">
      <span class="habito-ico" aria-hidden="true">${esc(h.act.emoji)}</span>
      <span class="habito-c"><b>${esc(h.act.title)}</b><small>${esc(M.textoRepite(h.act))}</small><span class="habito-puntos" aria-hidden="true">${h.ultimas.map(u => `<i class="${u.hecha ? 'si' : u.ymd === today ? 'hoy' : ''}"></i>`).join('')}</span></span>
      <span class="habito-n"><b>${h.pct === null ? '–' : `${h.pct}%`}</b><small>${h.racha > 1 ? `racha ${h.racha}` : `${h.hechas}/${h.total}`}</small></span>
    </button>`).join('') : '<p class="horas-vacio">Lo que repitas (gym, estudio, dormir a tiempo) aparece aquí con su racha.</p>';

  $('#calorMapa').innerHTML = `<div class="calor-dias" aria-hidden="true">${['L', '', 'X', '', 'V', '', 'D'].map(x => `<span>${x}</span>`).join('')}</div>` + M.calor(dia, today).map(sem => `<div class="calor-sem">${sem.map(d => (d.futuro ? '<span class="calor-d futuro"></span>' : `<button type="button" class="calor-d n${d.nivel}${d.tipo === 'guardia' ? ' g' : ''}${d.ymd === today ? ' hoy' : ''}" data-calor="${d.ymd}" aria-label="${esc(textoCalor(d))}"></button>`)).join('')}</div>`).join('');

  $('#horasHechas').innerHTML = `<div class="eyebrow">Horas cumplidas · 4 semanas</div>${barraHoras(horasCat, 'Marca lo que vas haciendo y verás en qué se va tu tiempo.')}`;

  // Últimos 14 días (de más antiguo a hoy)
  const chartData = [];
  let maxDone = 1;
  for (let i = 13; i >= 0; i--) {
    const ds = addDays(today, -i), entry = dia(ds);
    if (entry.hechas > maxDone) maxDone = entry.hechas;
    chartData.push({ date: ds, label: dowLetter(ds), total: entry.total, done: entry.hechas });
  }
  if (!selectedChartDate || !chartData.some(c => c.date === selectedChartDate)) selectedChartDate = today;
  const sel = chartData.find(x => x.date === selectedChartDate);
  $('#chartTooltip').textContent = `${mayus(weekdayName(sel.date))} ${longDate(sel.date)} · ${sel.done}/${sel.total} completadas (${sel.total ? Math.round((sel.done / sel.total) * 100) : 0}%)`;
  $('#historyChart').innerHTML = chartData.map(c => {
    const h = c.done > 0 ? Math.max(12, Math.round((c.done / maxDone) * 100)) : 0;
    const perfect = c.total > 0 && c.done === c.total;
    return `<button type="button" class="bar-col ${c.date === selectedChartDate ? 'selected' : ''} ${c.date === today ? 'is-today' : ''}" data-chart-day="${c.date}" aria-label="${esc(weekdayName(c.date))} ${longDate(c.date)}: ${c.done} de ${c.total}">
      <span class="bar-track"><span class="bar-fill ${perfect ? 'perfect' : ''}" style="height:${h}%"></span></span>
      <span class="bar-dow">${c.label}</span>
    </button>`;
  }).join('');
  $('#recentList').innerHTML = chartData.slice(-7).reverse().map(r => {
    const pct = r.total ? Math.round((r.done / r.total) * 100) : 0;
    return `<div class="recent-row">
      <span class="recent-date">${longDate(r.date)}</span>
      <span class="recent-track"><span class="recent-fill ${r.total > 0 && r.done === r.total ? 'perfect' : ''}" style="width:${pct}%"></span></span>
      <span class="recent-val">${r.done}/${r.total}</span>
    </div>`;
  }).join('');
}
const textoCalor = d => `${mayus(weekdayName(d.ymd))} ${longDate(d.ymd)}: ${d.total ? `${d.hechas} de ${d.total}` : 'nada planeado'}${d.tipo && d.tipo !== 'libre' ? `, ${d.tipo}` : ''}`;

// ---------- Mover y acomodar ----------
// Ratos ocupados de hoy para acomodar: lo pendiente con hora que no se pasó
const ocupadoHoy = sin => { const nm = minutesNow(), hecha = a => !!marks[markKey(a, todayYmd())]; return ocupadoDe(dayActs(todayYmd()).filter(a => !sin.includes(a.id)), hecha).filter(([, f]) => f > nm); };
function abrirMover(id) {
  const a = dayActs(currentDay).find(x => x.id === id);
  if (!a) return;
  const nm = minutesNow(), ya = clockFromMinutes(Math.min(1435, Math.ceil(nm / 5) * 5)), dur = Number(a.dur) || 30;
  const { plan } = M.acomodar({ pendientes: [{ id, dur }], ocupados: ocupadoHoy([id]), desde: nm + 15, hasta: Math.max(limitesDia()[1], nm) });
  const orig = acts.find(x => x.id === id), repite = orig.repeat && orig.repeat !== 'none';
  $('#moverDialogTitle').textContent = `Mover «${a.title}»`;
  $('#moverOpciones').innerHTML = [
    opcionHTML(`data-a="${ya}"`, '▶️', 'Ahora', `${ya} · ${formatDuration(dur)}`),
    plan.length ? opcionHTML(`data-a="${plan[0].start}"`, '🕒', 'En mi siguiente rato libre', `${plan[0].start} · cabe completa`) : '',
    opcionHTML('data-a="manana"', '➡️', 'Mañana', repite ? 'Solo esta vez' : 'A la misma hora'),
    repite ? opcionHTML('data-a="omitir"', '⏭️', 'Omitir solo hoy', 'Vuelve la próxima vez que toque') : opcionHTML('data-a="sinhora"', '🌿', 'Dejarla sin hora', 'Para cuando se pueda')
  ].join('');
  $('#moverDialog').dataset.id = id;
  $('#moverDialog').showModal();
}

let acomodo = null; // { lista: [{id, title, emoji, dur, va}], plan, fuera }
function calcularAcomodo() {
  const nm = minutesNow(), van = acomodo.lista.filter(x => x.va);
  Object.assign(acomodo, M.acomodar({ pendientes: van, ocupados: ocupadoHoy(acomodo.lista.map(x => x.id)), desde: nm + 5, hasta: limitesDia()[1] }));
  $('#acomodarLista').innerHTML = acomodo.lista.map(x => {
    const p = acomodo.plan.find(y => y.id === x.id);
    return `<label class="acomodar-fila"><input type="checkbox" data-va="${esc(x.id)}" ${x.va ? 'checked' : ''}><span class="rol-fila-t"><b>${esc(x.emoji)} ${esc(x.title)}</b><small>${!x.va ? (x.sinHora ? 'Se queda sin hora' : 'Se queda como está') : p ? `${p.start} a ${clockFromMinutes(minutesFromTime(p.start) + x.dur)}` : 'Hoy ya no cabe: pasa a mañana'}</small></span></label>`;
  }).join('');
  $('#acomodarOk').disabled = !van.length;
}
function abrirAcomodar() {
  const hoy = todayYmd(), g = M.clasificar(dayActs(hoy), { hecha: a => !!marks[markKey(a, hoy)], ahora: minutesNow(), esHoy: true });
  const pone = (a, sinHora) => ({ id: a.id, title: a.title, emoji: a.emoji || '✨', dur: Number(a.dur) || 30, sinHora, va: !sinHora && M.catDe(a) !== 'hospital' }); // el pase de visita que ya pasó no se repite en la tarde
  acomodo = { lista: g.vencidas.filter(a => !M.esRol(a)).map(a => pone(a, false)).concat(g.sinHora.map(a => pone(a, true))) };
  if (!acomodo.lista.length) { toast('No hay nada pendiente que acomodar'); return; }
  $('#acomodarDesc').textContent = `Las pongo en tus ratos libres, desde ahora hasta las ${ajustes.dormir}. Lo que ya tiene hora no se mueve.`;
  calcularAcomodo();
  $('#acomodarDialog').showModal();
}
function aplicarAcomodo() {
  const hoy = todayYmd(), { plan, fuera } = acomodo;
  $('#acomodarDialog').close();
  conDeshacer([plan.length ? plural(plan.length, 'acomodada', 'acomodadas') : '', fuera.length ? `${fuera.length} a mañana` : ''].filter(Boolean).join(' · '), () => {
    plan.forEach(p => ponerHora(acts.find(a => a.id === p.id), hoy, p.start));
    fuera.forEach(id => pasarAManana(acts.find(a => a.id === id), hoy));
  });
}

// ---------- Rutinas: crear y editar ----------
let rutina = null; // copia en edición
function abrirRutina(t) {
  rutina = t ? JSON.parse(JSON.stringify(t)) : { id: '', emoji: '📌', name: '', items: [] };
  rutina.items = (rutina.items || []).map(it => ({ ...it, iid: it.iid || uid() }));
  if (!t) rutina.items.push({ iid: uid(), emoji: '✨', title: '', start: '08:00', dur: 30, anytime: false, steps: [], scene: '' });
  $('#rutinaDialogTitle').textContent = t ? 'Editar rutina' : 'Nueva rutina';
  $('#tEmoji').value = rutina.emoji || '📌';
  $('#tName').value = rutina.name;
  $('#tBorrar').classList.toggle('hidden', !t);
  marcarChips('#tAuto', 'auto', [rutina.auto || '']);
  pintarItems();
  $('#rutinaDialog').showModal();
  $('#rutinaDialog').scrollTop = 0;
}
function pintarItems() {
  $('#tItems').innerHTML = rutina.items.map((it, i) => `<fieldset class="rut-item" data-item="${i}">
    <legend class="solo-lector">Actividad ${i + 1}</legend>
    <div class="title-row"><input class="emoji-box" data-c="emoji" maxlength="4" value="${esc(it.emoji || '✨')}" aria-label="Emoji de la actividad ${i + 1}"><input class="input-field" data-c="title" value="${esc(it.title)}" placeholder="Actividad" aria-label="Nombre de la actividad ${i + 1}" autocomplete="off" required><button type="button" class="trash-btn" data-quitar-item="${i}" aria-label="Quitar la actividad ${i + 1}">${ICONS.trash}</button></div>
    <div class="rut-item-h"><label>Hora<input type="time" class="input-field" data-c="start" value="${esc(it.start || '')}"></label><label>Minutos<input type="number" class="input-field" data-c="dur" inputmode="numeric" min="5" step="5" value="${Number(it.dur) || 30}" required></label></div>
  </fieldset>`).join('') || '<p class="rol-nota">Agrega la primera actividad.</p>';
}
function leerItem(e) {
  const c = e.target.dataset.c, f = e.target.closest('[data-item]');
  if (!c || !f) return;
  const it = rutina.items[Number(f.dataset.item)];
  it[c] = c === 'dur' ? Number(e.target.value) || 30 : e.target.value;
  if (c === 'start') it.anytime = !e.target.value;
}
function guardarRutina() {
  const previa = templates.find(t => t.id === rutina.id);
  rutina.emoji = $('#tEmoji').value.trim() || '📌';
  rutina.name = $('#tName').value.trim();
  rutina.items = rutina.items.filter(it => (it.title || '').trim()).map(it => {
    const antes = previa && (previa.items || []).find(x => x.iid === it.iid), cat = antes && antes.title === it.title ? M.catDe(it) : M.categoriaDeTexto(it.title) || M.catDe({ emoji: it.emoji });
    return { ...it, title: it.title.trim(), emoji: it.emoji || '✨', anytime: !it.start, cat, color: it.color || M.categoria(cat).color };
  }).sort((a, b) => (a.start || '99').localeCompare(b.start || '99'));
  if (!rutina.items.length) { toast('Agrega al menos una actividad'); return false; }
  const sinRol = rutina.auto && !rolModelo().guardias.length;
  $('#rutinaDialog').close();
  conDeshacer(rutina.auto ? `«${rutina.name}»: ${TEXTO_AUTO[rutina.auto].toLowerCase()}` : 'Rutina guardada', () => {
    if (previa) templates = templates.map(t => (t === previa ? rutina : t));
    else templates = [{ ...rutina, id: uid() }, ...templates];
    sincronizarAutomaticas();
  });
  if (sinRol) abrirRol();
  return true;
}

// ---------- Bienvenida: armar mi semana en 3 pasos ----------
let bienv = null;
const CUIDAR = [
  { id: 'estudio', emoji: '📚', nombre: 'Estudiar', sub: '1 h, los días sin guardia', acts: [{ title: 'Estudiar', cat: 'estudio', emoji: '📚', start: '20:00', dur: 60, repeat: 'daily', solo: ['libre'], steps: ['Repasar tema', 'Preguntas'] }] },
  { id: 'ejercicio', emoji: '💪', nombre: 'Ejercicio', sub: 'L, X y V, sin guardia', acts: [{ title: 'Ejercicio', cat: 'ejercicio', emoji: '💪', start: '18:30', dur: 45, repeat: 'dias', dias: [1, 3, 5], solo: ['libre'] }] },
  { id: 'dormir', emoji: '🌙', nombre: 'Dormir a tiempo', sub: 'Aviso para desconectar', acts: [{ title: 'Desconectar', cat: 'descanso', emoji: '🌙', start: '22:00', dur: 30, repeat: 'daily', solo: ['posguardia', 'libre'], steps: ['Teléfono a cargar lejos', 'Preparar ropa de mañana'] }] },
  { id: 'comer', emoji: '🍽️', nombre: 'Comer con calma', sub: 'Media hora sin pantallas', acts: [{ title: 'Comer sin pantallas', cat: 'comida', emoji: '🍽️', start: '15:30', dur: 30, repeat: 'daily' }] },
  { id: 'agua', emoji: '💧', nombre: 'Tomar agua', sub: 'Todos los días', acts: [{ title: 'Tomar agua', cat: 'comida', emoji: '💧', start: '', dur: 5, repeat: 'daily' }] },
  { id: 'familia', emoji: '👨‍👩‍👧', nombre: 'Familia y amigos', sub: 'Los domingos libres', acts: [{ title: 'Familia y amigos', cat: 'personal', emoji: '💛', start: '14:00', dur: 180, repeat: 'dias', dias: [0], solo: ['libre'] }] }
];
function abrirBienvenida() {
  if (sinNucleo()) return;
  bienv = { paso: 1, cada: rolModelo().guardias.length ? 'ya' : '', inicio: '', turno: '07:00|07:00', hosp: true, post: true, hEnt: '07:00', hSal: '15:00', cuidar: ['estudio', 'ejercicio', 'dormir'], rutinas: true };
  pintarBienvenida();
  $('#bienvDialog').showModal();
}
function pintarBienvenida() {
  const b = bienv, m = rolModelo(), hayRol = b.cada === 'ya' || Number(b.cada) > 0;
  document.querySelectorAll('#bienvPasos i').forEach((x, i) => x.classList.toggle('on', i < b.paso));
  $('#bienvDialogTitle').textContent = ['¿Haces guardias?', '¿Cuál es tu horario entre semana?', '¿Qué quieres cuidar?'][b.paso - 1];
  $('#bienvAtras').textContent = b.paso === 1 ? 'Ahora no' : 'Atrás';
  $('#bienvSig').textContent = b.paso === 3 ? 'Armar mi semana' : 'Siguiente';
  $('#bienvSig').disabled = b.paso === 1 && (b.cada === '' || (Number(b.cada) > 0 && !b.inicio));
  const chip = (dato, val, on, txt) => `<button type="button" class="chip-btn ${on ? 'on' : ''}" data-${dato}="${val}" aria-pressed="${on}">${txt}</button>`;
  if (b.paso === 1) {
    $('#bienvCuerpo').innerHTML = b.cada === 'ya'
      ? `<div class="bienv-ya"><b>Ya tengo tu rol: ${esc(m.guardias[0].nombre)}</b><small>${cadaTexto(m.guardias[0].n)} · ${horarioTexto(m.guardias[0])}${m.fuente === 'tyo' ? ' · de TyO Assist' : ''}</small></div>`
      : `<div class="chips-row grandes" role="group" aria-label="Cada cuántos días tienes guardia">${[['3', 'Cada 3 días'], ['4', 'Cada 4 días'], ['5', 'Cada 5 días'], ['7', 'Una por semana'], ['0', 'No hago guardias']].map(([v, t]) => chip('cada', v, b.cada === v, t)).join('')}</div>
        ${Number(b.cada) > 0 ? `<div class="field-row"><label class="field"><span>Tu próxima guardia</span><input id="bInicio" class="input-field" type="date" value="${b.inicio}" data-b="inicio" required></label></div>
        <div class="field"><span id="bTurnoLbl">¿De cuánto es?</span><div class="chips-row grandes" role="group" aria-labelledby="bTurnoLbl">${[['07:00|07:00', '24 h'], ['07:00|15:00', '32 h, salgo a las 15:00'], ['19:00|07:00', 'De noche']].map(([v, t]) => chip('turno', v, b.turno === v, t)).join('')}</div></div><p class="rol-nota">Si es otro horario, lo ajustas después en Guardias.</p>` : ''}`;
  } else if (b.paso === 2) {
    $('#bienvCuerpo').innerHTML = `<div class="chips-row grandes" role="group" aria-label="Horario entre semana">${chip('hosp', '1', b.hosp, 'Hospital o consulta')}${chip('hosp', '0', !b.hosp, 'No tengo horario fijo')}</div>
      ${b.hosp ? `<div class="field-row"><label class="field"><span>Entro a las</span><input class="input-field" type="time" value="${b.hEnt}" data-b="hEnt"></label><label class="field"><span>Salgo a las</span><input class="input-field" type="time" value="${b.hSal}" data-b="hSal"></label></div>${hayRol ? `<label class="switch-row"><span><span class="switch-title">En posguardia también voy</span><span class="switch-sub">Si descansas ese día, apágalo</span></span><span class="switch"><input type="checkbox" data-b="post" ${b.post ? 'checked' : ''}><span class="switch-track"></span></span></label>` : ''}<p class="rol-nota">De lunes a viernes. En vacaciones no aparece${hayRol ? ' y en guardia cuenta tu turno completo' : ''}.</p>` : ''}`;
  } else {
    $('#bienvCuerpo').innerHTML = `<div class="cuidar-grid" role="group" aria-label="Qué quieres cuidar">${CUIDAR.map(c => `<button type="button" class="cuidar ${b.cuidar.includes(c.id) ? 'on' : ''}" data-cuidar="${c.id}" aria-pressed="${b.cuidar.includes(c.id)}"><span aria-hidden="true">${c.emoji}</span><b>${c.nombre}</b><small>${hayRol ? c.sub : c.sub.replace(/, (?:los días )?sin guardia| libres/g, '')}</small></button>`).join('')}</div>
      ${hayRol ? `<label class="switch-row"><span><span class="switch-title">${b.hosp && b.post ? 'Rutina de guardia' : 'Rutinas de guardia y posguardia'}</span><span class="switch-sub">${b.hosp && b.post ? 'Se pone sola cuando te toca' : 'Se ponen solas cuando te toca'}</span></span><span class="switch"><input type="checkbox" data-b="rutinas" ${b.rutinas ? 'checked' : ''}><span class="switch-track"></span></span></label>` : ''}<p class="rol-nota">Después puedes cambiar horas, días o quitar lo que no te sirva.</p>`;
  }
}
function terminarBienvenida() {
  const b = bienv, hoy = todayYmd(), nuevoRol = Number(b.cada) > 0, hayRol = nuevoRol || b.cada === 'ya';
  $('#bienvDialog').close();
  currentDay = hoy;
  switchView('viewSemana');
  semanaLunes = null;
  cambiarGuardias('Tu semana está lista', () => {
    if (nuevoRol) {
      const n = Number(b.cada), [ent, sal] = b.turno.split('|');
      escribirRol({ nombre: nombreRol(n), n, inicio: b.inicio, ent, sal, sig: true });
      ajustes.guardiasEnDia = true;
    }
    ajustes.sinRol = !hayRol;
    const alta = x => {
      const cat = M.categoria(x.cat), a = { id: uid(), date: hoy, emoji: cat.emoji, color: cat.color, anytime: !x.start, steps: [], scene: '', remindMin: x.start ? 15 : 0, ...JSON.parse(JSON.stringify(x)) };
      if (!hayRol) delete a.solo;
      if (!acts.some(y => y.title === a.title && y.repeat === a.repeat && (y.start || '') === (a.start || '') && (!y.hasta || y.hasta >= hoy))) acts.push(a); // correrlo dos veces no duplica
    };
    if (b.hosp) alta({ title: 'Hospital', cat: 'hospital', start: b.hEnt, dur: Math.max(30, (minutesFromTime(b.hSal) - minutesFromTime(b.hEnt) + 1440) % 1440 || 480), repeat: 'weekdays', solo: b.post ? ['posguardia', 'libre'] : ['libre'] });
    CUIDAR.filter(c => b.cuidar.includes(c.id)).forEach(c => c.acts.forEach(alta));
    // La rutina de posguardia es para descansar en la mañana: no se pone si ese día también se va al hospital
    const solas = { 'tpl-guardia': 'guardia', ...(b.hosp && b.post ? {} : { 'tpl-posguardia': 'posguardia' }) };
    if (hayRol && b.rutinas) templates.forEach(t => { if (solas[t.id]) t.auto = solas[t.id]; });
    guardarAjustes();
    sincronizarAutomaticas();
  });
}

// ---------- Ajustes ----------
function abrirAjustes() {
  $('#ajDespertar').value = ajustes.despertar;
  $('#ajDormir').value = ajustes.dormir;
  renderScenes();
  updateNotifUI();
  const planes = RAR ? Object.values(RAR.getStudyMeta()).map(x => `${x.label} (${x.count})`) : [];
  $('#raBridgeMeta').textContent = planes.length ? `Incluye tus planes de estudio: ${planes.join(', ')}.` : '';
  $('#selftest-output').innerHTML = '';
  $('#ajustesDialog').showModal();
  $('#ajustesDialog').scrollTop = 0;
}
function renderScenes() {
  $('#scenesList').innerHTML = scenes.length ? scenes.map(s => `
    <div class="surface scene-card">
      <button type="button" class="scene-trigger" data-run-scene="${esc(s.id)}">
        <span class="scene-icon">${esc(s.emoji || '💡')}</span>
        <span class="scene-info">
          <span class="scene-name">${esc(s.name)}</span>
          <span class="scene-status ${s.atajo ? 'connected' : ''}"><i></i>${s.atajo ? `Atajo «${esc(s.atajo)}»` : 'Sin atajo'}</span>
        </span>
      </button>
      <button type="button" class="scene-edit-pill" data-edit-scene="${esc(s.id)}" aria-label="Editar ${esc(s.name)}">Editar</button>
    </div>`).join('') : '<p class="rol-nota">Todavía no hay atajos.</p>';
}
function updateNotifUI() {
  const btn = $('#notifBtn');
  const txt = $('#notifStatusText');
  if (!('Notification' in window)) {
    txt.textContent = 'En el iPhone, primero agrega Resident Assist a tu pantalla de inicio';
    btn.disabled = true;
    btn.textContent = 'No disponible';
  } else if (Notification.permission === 'granted') {
    txt.textContent = 'Activos mientras la app esté abierta';
    btn.disabled = true;
    btn.textContent = 'Activos';
  } else if (Notification.permission === 'denied') {
    txt.textContent = 'Bloqueados en los ajustes del teléfono o del navegador';
    btn.disabled = true;
    btn.textContent = 'Bloqueados';
  } else {
    txt.textContent = 'Te avisa antes y al iniciar cada bloque';
    btn.disabled = false;
    btn.textContent = 'Activar';
  }
}

function openSceneDialog(s) {
  editingSceneId = s ? s.id : null;
  $('#sceneDialogTitle').textContent = s ? 'Editar atajo' : 'Nuevo atajo';
  $('#sEmoji').value = s ? (s.emoji || '💡') : '💡';
  $('#sName').value = s ? s.name : '';
  $('#sAtajo').value = s ? (s.atajo || '') : '';
  $('#sNota').textContent = s && s.url && !s.atajo ? 'Esta escena usaba un webhook. Ya no corre: por seguridad, Ritmo no se conecta a otros sitios. Usa un atajo del iPhone.' : 'Créalo antes en la app Atajos del iPhone y escribe aquí el mismo nombre.';
  $('#delScene').classList.toggle('hidden', !s);
  $('#sceneDialog').showModal();
}

// ---------- Respaldo ----------
// Quita la URL del webhook de cada escena: es un secreto (igual que un token de IA),
// no debe quedar en un archivo de respaldo. body/payload no identifica nada y se conserva.
function buildExportPayload() {
  let rol = null;
  try { rol = JSON.parse(localStorage.getItem('ra_v1_rol') || 'null'); } catch {}
  return {
    app: 'ritmo',
    version: RITMO_CFG.version,
    acts: paraGuardar(acts),
    scenes: scenes.map(s => ({ ...s, url: '' })),
    templates,
    marks,
    guardias,
    ajustes,
    enfoque,
    rol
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

function importarRespaldo(d) {
  const lista = d && (d.acts || d.activities), obj = x => x && typeof x === 'object' && !Array.isArray(x);
  if (!Array.isArray(lista)) throw new Error('no es un respaldo de Ritmo');
  acts = leerActs(lista.filter(a => obj(a) && a.id && /^\d{4}-\d{2}-\d{2}$/.test(a.date || '')));
  acts.forEach(a => { if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(a.start || '')) { a.start = ''; a.anytime = true; } if (a.sourceHref && !enlaceSeguro(a.sourceHref)) a.sourceHref = ''; });
  if (Array.isArray(d.scenes)) scenes = mergeImportedScenes(scenes, d.scenes);
  const t = d.templates || d.routines;
  const horaBien = h => (/^([01]\d|2[0-3]):[0-5]\d$/.test(h || '') ? h : '');
  if (Array.isArray(t)) templates = t.filter(obj).map(x => ({ ...x, items: (Array.isArray(x.items) ? x.items : []).filter(obj).map(it => ({ ...it, start: horaBien(it.start), anytime: !horaBien(it.start) })) }));
  if (obj(d.marks)) marks = d.marks;
  if (obj(d.guardias)) guardias = { v: 1, guardias: [], vacaciones: [], cambios: [], ...d.guardias };
  if (obj(d.ajustes)) ajustes = { ...ajustes, ...d.ajustes, rolSync: '' };
  if (obj(d.enfoque)) enfoque = d.enfoque;
  store.set('enfoque', enfoque);
  if (obj(d.rol) && !localStorage.getItem('ra_v1_rol')) localStorage.setItem('ra_v1_rol', JSON.stringify(d.rol)); // el rol de este teléfono manda
  guardarGuardias();
  guardarAjustes();
  sincronizarGuardiasEnDia();
}

// ---------- Conectar botones ----------
function iniciarVistas() {
  // Semana
  $('#semPrev').onclick = () => { semanaLunes = addDays(semanaLunes, -7); renderSemana(); };
  $('#semNext').onclick = () => { semanaLunes = addDays(semanaLunes, 7); renderSemana(); };
  $('#semHoy').onclick = () => { semanaLunes = startOfWeek(todayYmd()); renderSemana(); };
  $('#semDias').addEventListener('click', e => { const b = e.target.closest('[data-ir-dia]'); if (b) { currentDay = b.dataset.irDia; switchView('viewDay'); } });

  // Guardias
  const mes = d => { const [y, m] = monthCursor.split('-').map(Number), f = new Date(y, m - 1 + d, 1); renderMonthCalendar(`${f.getFullYear()}-${pad(f.getMonth() + 1)}`); };
  $('#prevMonthBtn').onclick = () => mes(-1);
  $('#nextMonthBtn').onclick = () => mes(1);
  $('#monthGrid').addEventListener('click', e => { const b = e.target.closest('[data-pick-day]'); if (b) abrirDia(b.dataset.pickDay); });
  $('#diaOpciones').addEventListener('click', alElegirDia);
  $('#viewGuardias').addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    const d = b.dataset;
    if ('rolNuevo' in d) abrirRol();
    else if ('rolOtra' in d) abrirRol('otra');
    else if (d.rolEditar) abrirRol(d.rolEditar);
    else if ('vacNueva' in d) abrirVacaciones();
    else if (d.quitarVac) quitarVacaciones(d.quitarVac);
    else if (d.quitarCambio) cambiarGuardias('Cambio quitado', () => { guardias.cambios = guardias.cambios.filter(c => c.id !== d.quitarCambio); });
    else if (d.fuente) { store.set('rol_fuente', d.fuente); sincronizarGuardiasEnDia(); renderGuardias(); toast(d.fuente === 'tyo' ? 'Usando tu rol de TyO Assist' : 'Usando el rol de las otras apps'); }
    else if ('compartir' in d) compartirMes();
    else if ('rolIcs' in d) guardiasIcs();
  });
  $('#rolLista').addEventListener('change', e => {
    if (e.target.id !== 'rolEnDia') return;
    ajustes.guardiasEnDia = e.target.checked;
    ajustes.rolSync = '';
    guardarAjustes();
    sincronizarGuardiasEnDia();
    toast(e.target.checked ? 'Tus guardias aparecen en Hoy' : 'Ya no aparecen como actividad');
  });
  $('#rolCadaChips').addEventListener('click', e => { const b = e.target.closest('[data-cada]'); if (b) { $('#rolCada').value = b.dataset.cada; pintarRol(); } });
  $('#rolHorarios').addEventListener('click', e => { const b = e.target.closest('[data-ent]'); if (b) { $('#rolEnt').value = b.dataset.ent; $('#rolSal').value = b.dataset.sal; $('#rolSig').checked = b.dataset.sig === '1'; pintarRol(); } });
  $('#rolForm').addEventListener('input', pintarRol);
  alEnviar('#rolForm', '#rolDialog', guardarRol);
  $('#rolQuitar').onclick = async () => {
    if (!await confirmSheet(rolEditando === 'ra' ? 'Se quita de Ritmo y de todas tus especialidades en este teléfono.' : 'Se quita esta guardia de Ritmo.', { title: 'Quitar guardia', confirmLabel: 'Quitar' })) return;
    $('#rolDialog').close();
    cambiarGuardias('Guardia quitada', () => {
      archivarRol(rolModelo().guardias.find(g => g.id === rolEditando), addDays(todayYmd(), -1));
      if (rolEditando === 'ra') localStorage.removeItem('ra_v1_rol');
      else guardias.guardias = guardias.guardias.filter(g => g.id !== rolEditando);
      guardias.cambios = guardias.cambios.filter(c => c.gid !== rolEditando);
    });
  };
  alEnviar('#vacForm', '#vacDialog', guardarVacaciones);

  // Avances
  $('#historyChart').addEventListener('click', e => { const b = e.target.closest('[data-chart-day]'); if (b) { selectedChartDate = b.dataset.chartDay; renderHistorial(); } });
  $('#calorMapa').addEventListener('click', e => {
    const b = e.target.closest('[data-calor]');
    if (!b) return;
    document.querySelectorAll('#calorMapa .sel').forEach(x => x.classList.remove('sel'));
    b.classList.add('sel');
    $('#calorTooltip').textContent = b.getAttribute('aria-label');
  });
  $('#habitosList').addEventListener('click', e => { const b = e.target.closest('[data-habito]'); if (b) editar(b.dataset.habito); });

  // Mover y acomodar
  $('#moverOpciones').addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (b) { $('#moverDialog').close(); mover($('#moverDialog').dataset.id, currentDay, b.dataset.a); } });
  $('#acomodarLista').addEventListener('change', e => { const x = acomodo.lista.find(y => y.id === e.target.dataset.va); if (x) { x.va = e.target.checked; calcularAcomodo(); } });
  $('#acomodarOk').onclick = aplicarAcomodo;

  // Rutinas
  $('#tAuto').addEventListener('click', e => { const b = e.target.closest('[data-auto]'); if (b) { rutina.auto = b.dataset.auto; marcarChips('#tAuto', 'auto', [rutina.auto]); } });
  $('#tItems').addEventListener('input', leerItem);
  $('#tItems').addEventListener('click', e => { const b = e.target.closest('[data-quitar-item]'); if (b) { rutina.items.splice(Number(b.dataset.quitarItem), 1); pintarItems(); } });
  $('#tAdd').onclick = () => {
    const u = rutina.items[rutina.items.length - 1], ini = u && u.start ? clockFromMinutes(minutesFromTime(u.start) + (Number(u.dur) || 30)) : '08:00';
    rutina.items.push({ iid: uid(), emoji: '✨', title: '', start: ini, dur: 30, anytime: false, steps: [], scene: '' });
    pintarItems();
    $('#tItems').lastElementChild.querySelector('[data-c="title"]').focus();
  };
  $('#rutinaForm').addEventListener('submit', e => { e.preventDefault(); guardarRutina(); });
  $('#tBorrar').onclick = async () => {
    if (!await confirmSheet(`¿Borrar la rutina «${rutina.name}»?${rutina.auto ? ' Deja de ponerse sola; lo que ya hiciste se queda en Avances.' : ''}`, { title: 'Borrar rutina', confirmLabel: 'Borrar' })) return;
    $('#rutinaDialog').close();
    conDeshacer('Rutina borrada', () => { templates = templates.filter(t => t.id !== rutina.id); sincronizarAutomaticas(); });
  };

  // Bienvenida
  $('#bienvCuerpo').addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.cada) bienv.cada = b.dataset.cada;
    else if (b.dataset.turno) bienv.turno = b.dataset.turno;
    else if (b.dataset.hosp) bienv.hosp = b.dataset.hosp === '1';
    else if (b.dataset.cuidar) bienv.cuidar = bienv.cuidar.includes(b.dataset.cuidar) ? bienv.cuidar.filter(x => x !== b.dataset.cuidar) : [...bienv.cuidar, b.dataset.cuidar];
    const foco = ['cada', 'turno', 'hosp', 'cuidar'].map(k => (b.dataset[k] ? `[data-${k}="${b.dataset[k]}"]` : '')).join('');
    pintarBienvenida();
    if (foco) $('#bienvCuerpo').querySelector(foco).focus();
  });
  $('#bienvCuerpo').addEventListener('input', e => {
    const k = e.target.dataset.b;
    if (k) bienv[k] = e.target.type === 'checkbox' ? e.target.checked : e.target.value || (k === 'inicio' ? '' : bienv[k]);
    if (k === 'inicio') $('#bienvSig').disabled = !bienv.inicio;
  });
  $('#bienvAtras').onclick = () => { if (bienv.paso === 1) $('#bienvDialog').close(); else { bienv.paso--; pintarBienvenida(); } };
  $('#bienvSig').onclick = () => { if (bienv.paso === 3) terminarBienvenida(); else { bienv.paso++; pintarBienvenida(); } };

  // Ajustes
  $('#ajustesBtn').onclick = abrirAjustes;
  $('#ajDespertar').onchange = e => { ajustes.despertar = e.target.value || '06:00'; guardarAjustes(); renderActiveView(); };
  $('#ajDormir').onchange = e => { ajustes.dormir = e.target.value || '22:30'; guardarAjustes(); renderActiveView(); };
  $('#ajBienvBtn').onclick = () => { $('#ajustesDialog').close(); abrirBienvenida(); };
  $('#notifBtn').onclick = async () => {
    if (!('Notification' in window)) return;
    await Notification.requestPermission();
    updateNotifUI();
    if (Notification.permission === 'granted') toast('Avisos activados');
  };
  $('#notifTestBtn').onclick = () => { notify('🔔 Prueba de aviso · Ritmo', 'Así se verán tus recordatorios.', './'); };
  $('#exportIcsBtn').onclick = () => {
    if (!RAR) return;
    const t = todayYmd(), evs = RAR.paraIcs(acts, t, 60);
    if (!evs.length) { toast('No hay actividades para exportar'); return; }
    RAR.downloadICS(evs, `ritmo-${t}.ics`, 'Ritmo · Resident Assist');
    toast(`Calendario listo (${evs.length} eventos)`);
  };
  $('#exportBtn').onclick = () => {
    const blob = new Blob([JSON.stringify(buildExportPayload(), null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `ritmo-respaldo-${todayYmd()}.json`;
    a.click();
    toast('Respaldo descargado');
  };
  $('#importFile').onchange = async e => {
    const f = e.target.files[0];
    if (!f) return;
    let d = null;
    try { d = JSON.parse(await f.text()); if (!Array.isArray(d.acts || d.activities)) d = null; } catch { d = null; }
    e.target.value = '';
    if (!d) { toast('Ese archivo no es un respaldo de Ritmo'); return; }
    if (acts.length && !await confirmSheet('Lo que hay ahora en Ritmo se reemplaza por lo del archivo.', { title: 'Restaurar respaldo', confirmLabel: 'Restaurar' })) return;
    $('#ajustesDialog').close();
    conDeshacer('Respaldo restaurado', () => importarRespaldo(d));
  };

  // Atajos del iPhone
  $('#newSceneBtn').onclick = () => openSceneDialog(null);
  $('#scenesList').addEventListener('click', e => {
    const ed = e.target.closest('[data-edit-scene]');
    if (ed) { openSceneDialog(scenes.find(x => x.id === ed.dataset.editScene)); return; }
    const run = e.target.closest('[data-run-scene]');
    if (run) triggerScene(scenes.find(x => x.id === run.dataset.runScene));
  });
  alEnviar('#sceneForm', '#sceneDialog', () => {
    const data = { emoji: $('#sEmoji').value.trim() || '💡', name: $('#sName').value.trim(), atajo: $('#sAtajo').value.trim() };
    if (editingSceneId) Object.assign(scenes.find(x => x.id === editingSceneId), data);
    else scenes.push({ id: uid(), url: '', body: '', ...data });
    save();
    renderScenes();
    toast('Atajo guardado');
  });
  $('#cancelScene').onclick = $('#cancelScene2').onclick = () => $('#sceneDialog').close();
  $('#delScene').onclick = async () => {
    const s = scenes.find(x => x.id === editingSceneId);
    if (!s || !await confirmSheet(`¿Borrar «${s.name}»?`, { title: 'Borrar atajo', confirmLabel: 'Borrar' })) return;
    scenes = scenes.filter(x => x.id !== s.id);
    acts.forEach(a => { if (a.scene === s.id) a.scene = ''; });
    save();
    $('#sceneDialog').close();
    renderScenes();
    toast('Atajo borrado');
  };
}

terminarArranque();
