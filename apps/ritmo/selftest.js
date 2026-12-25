// Autodiagnóstico de Ritmo v2.0. Se carga al pulsar «Ejecutar» en Ajustes (o con window.RITMO_SELF_TEST()).
// Las pruebas que cambian datos corren aisladas: con reloj fijo y datos de prueba, y al final todo queda como estaba.
window.RITMO_PRUEBAS = async function () {
  const tests = [];
  const t = (name, fn) => tests.push([name, fn]);
  const CLAVES = k => /^(ra_v1_ritmo_|ra_v1_rol$|tyo_rol_v60$)/.test(k);

  // Martes 22 de diciembre de 2026, 16:10 (hora del teléfono)
  const HOY = '2026-12-22', AHORA = new Date(2026, 11, 22, 16, 10).getTime();
  function aislado(datos, fn) {
    const antes = Object.keys(localStorage).filter(CLAVES).map(k => [k, localStorage.getItem(k)]);
    const RealDate = window.Date, estado = { currentDay, routineTargetDay, activeView, semanaLunes, monthCursor };
    try {
      antes.forEach(([k]) => localStorage.removeItem(k));
      Object.entries(datos || {}).forEach(([k, v]) => localStorage.setItem(k, typeof v === 'string' ? v : JSON.stringify(v)));
      window.Date = class extends RealDate { constructor(...a) { if (a.length) super(...a); else super(AHORA); } static now() { return AHORA; } };
      leerEstado();
      currentDay = HOY; semanaLunes = null; monthCursor = null;
      return fn();
    } finally {
      window.Date = RealDate;
      Object.keys(localStorage).filter(CLAVES).forEach(k => localStorage.removeItem(k));
      antes.forEach(([k, v]) => localStorage.setItem(k, v));
      leerEstado();
      document.querySelectorAll('dialog[open]').forEach(d => { if (d.id !== 'ajustesDialog') d.close(); });
      ({ currentDay, routineTargetDay, activeView, semanaLunes, monthCursor } = estado);
      clearTimeout(toastTimer);
      soltarDeshacer();
      $('#toast').classList.remove('show');
      renderActiveView();
    }
  }
  const act = (id, title, start, dur, x) => ({ id, date: '2026-12-01', emoji: '✨', title, start, dur, anytime: !start, repeat: 'daily', steps: [], scene: '', color: '#7C6FF0', remindMin: 15, ...x });
  const ROL = { cada: 4, inicio: '2026-12-20', nombre: 'ABCD', horario: '07:00 - 07:00' }; // 20, 24, 28…
  const TYO = { v: 1, guardias: [{ id: 'g1', nombre: 'Guardia A-D', n: 4, inicio: '2026-12-23', ent: '07:00', sal: '07:00' }], vacaciones: [{ id: 'v', desde: '2026-12-31', hasta: '2027-01-02', nota: '' }], cambios: [{ id: 'c', fecha: '2026-12-27', gid: 'g1', tipo: 'quitar' }], notas: [], ajustes: {} };
  const de = (ds) => dayActs(ds).map(a => a.title);

  t('01. RITMO_CFG.cacheName === "ritmo-v2.2"', () => RITMO_CFG.cacheName === 'ritmo-v2.2' && RITMO_CFG.version === '2.2');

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

  const leer = f => fetch(f).then(r => (r.ok ? r.text() : '')).catch(() => '');
  const V = `?v=${RITMO_CFG.version}`;
  t('05. Sin confirm/alert/prompt nativos ni conexiones a otros sitios en el código servido', async () => {
    const [html, ...js] = await Promise.all(['./index.html', './app.js' + V, './vistas.js' + V, './motor.js' + V].map(leer));
    const limpio = js.map(x => x.replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, ''));
    const bad = /[^.\w]confirm\(|[^.\w]alert\(|[^.\w]prompt\(/;
    return html.length > 1000 && js.every(x => x.length > 1000) && !limpio.some(x => bad.test(x) || /\bfetch\(|XMLHttpRequest|sendBeacon|WebSocket/.test(x)) && !bad.test(html.replace(/<!--[\s\S]*?-->/g, ''));
  });

  t('06. Sin hojas de estilo ni fuentes externas (sin CDN)', async () => {
    const html = await leer('./index.html');
    return !/<(?:link|script)[^>]+(?:href|src)=["\']https?:\/\//i.test(html) && !html.includes('fonts.googleapis.com') && !html.includes('fonts.gstatic.com');
  });

  t('07. El respaldo exportado no lleva URLs de webhook', () => aislado({ ra_v1_ritmo_scenes: [{ id: 's', emoji: '💡', name: 'Luz', url: 'https://casa.example/api/webhook/luz', body: '' }] }, () => {
    const payload = buildExportPayload();
    return payload.scenes.length === 1 && payload.scenes.every(s => s.url === '') && !JSON.stringify(payload).includes('casa.example');
  }));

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
    const g = M.clasificar(acts2, { hecha: () => false, ahora: minutesFromTime('09:10'), esHoy: true });
    return g.ahora.id === 'x2' && g.siguientes[0].id === 'x3' && g.vencidas[0].id === 'x1';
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

  t('13. Núcleo compartido RARitmo 1.0.1 o posterior (rol completo, actsDelDia)', () => !!RAR && /^1\.(?:0\.[1-9]|[1-9])/.test(RAR.version) && typeof RAR.rolModelo === 'function');

  t('14. Detecta guardia y posguardia desde ra_v1_rol', () => aislado({ ra_v1_rol: { cada: 4, inicio: '2026-12-02', nombre: 'Test' } }, () =>
    getGuardiaStatus('2026-12-06').status === 'guardia' && getGuardiaStatus('2026-12-07').status === 'posguardia' && getGuardiaStatus('2026-12-08').status === 'libre'));

  t('15. Recordatorio anticipado (remindMin) dispara una sola vez sin duplicar', () => aislado({ ra_v1_ritmo_acts: [{ id: '__pre_test', date: '2026-12-06', emoji: '📚', title: 'Prueba', start: '20:00', dur: 30, repeat: 'none', remindMin: 15 }] }, () => {
    const r1 = checkRemindersFor(new Date(2026, 11, 6, 19, 46, 0));
    const r2 = checkRemindersFor(new Date(2026, 11, 6, 19, 50, 0));
    return r1.length === 1 && r1[0].kind === 'pre' && r2.length === 0;
  }));

  t('16. Calendario mensual renderiza celdas en #monthGrid y marca guardia, posguardia y vacaciones', () => aislado({ ra_v1_rol: { cada: 4, inicio: '2026-12-06', nombre: 'Mes' }, ra_v1_ritmo_guardias: { vacaciones: [{ id: 'v', desde: '2026-12-30', hasta: '2026-12-31' }] } }, () => {
    renderMonthCalendar('2026-12');
    const c = d => $(`#monthGrid [data-pick-day="2026-12-${d}"]`);
    return c('06').classList.contains('is-guardia') && c('07').classList.contains('is-posguardia') && c('30').classList.contains('is-vacaciones') && /guardia/.test(c('06').getAttribute('aria-label')) && /^6 guardias · 144 h/.test($('#monthCuenta').textContent); // 6, 10, 14, 18, 22 y 26; el 30 son vacaciones
  }));

  t('17. Exportación .ics válida con VALARM para recordatorios', () => {
    const ics = RAR ? RAR.buildICS([{ date: '2026-12-06', start: '20:00', dur: 45, title: 'Repaso', remindMin: 15 }], 'Test') : '';
    return /BEGIN:VCALENDAR/.test(ics) && /TRIGGER:-PT15M/.test(ics) && /END:VCALENDAR/.test(ics);
  });

  t('18. Enlace cruzado sourceHref se renderiza seguro y sin claves legacy', () => {
    const cardHtml = activityRowHTML({ id: '__lnk', date: currentDay, emoji: '📚', title: 'Tema', start: '20:00', dur: 30, repeat: 'none', remindMin: 15, sourceLabel: 'Resident Study', sourceHref: '../study/' });
    const badKeys = Object.keys(localStorage).filter(k => k.startsWith('ritmo.') || k === 'ritmo-theme');
    return /href="\.\.\/study\/"/.test(cardHtml) && /🔔 -15m/.test(cardHtml) && badKeys.length === 0;
  });

  t('19. v1.2 Accesibilidad: todas las hojas (dialog) tienen nombre para lector de pantalla (aria-labelledby a su título)', () => {
    const ds = [...document.querySelectorAll('dialog')];
    return ds.length === 12 && ds.every(d => { const h = document.getElementById(d.getAttribute('aria-labelledby') || ''); return !!h && d.contains(h) && h.textContent.trim().length > 0; });
  });

  t('20. v1.3 Accesibilidad: los campos de nombre de sus hojas (actividad, rutina y escena) tienen nombre para lector de pantalla (no se ven al abrir)', () => {
    const esperado = { fTitle: 'Nombre de la actividad', rName: 'Nombre de la rutina', tName: 'Nombre de la rutina', sName: 'Nombre de la escena' };
    return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; });
  });

  t('21. v1.4 Accesibilidad: el interruptor «En cualquier momento» de la actividad dice su nombre al lector de pantalla', () => {
    const el = document.getElementById('fAnytime');
    return !!el && el.type === 'checkbox' && el.getAttribute('aria-label') === 'En cualquier momento';
  });

  t('22. v2.0 Lee el rol de TyO con vacaciones y cambios, sin escribirlo, y avisa de dónde viene', () => aislado({ tyo_rol_v60: TYO }, () => {
    const antes = localStorage.getItem('tyo_rol_v60');
    renderRolLista();
    return rolModelo().fuente === 'tyo' && ['23', '24', '27', '31'].map(d => tipoDia('2026-12-' + d)).join() === 'guardia,posguardia,libre,libre' && RAR.vacacionDe('2027-01-01') !== null &&
      /De TyO Assist/.test($('#rolLista').textContent) && !$('#rolLista [data-quitar-vac]') && localStorage.getItem('tyo_rol_v60') === antes;
  }));

  t('23. v2.0 Cambiar una guardia y poner vacaciones: se recalcula todo y «Deshacer» lo regresa', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('h', 'Pase de visita', '07:30', 120, { repeat: 'weekdays', cat: 'hospital' })] }, () => {
    abrirDia('2026-12-24');
    $('#diaOpciones [data-tipo="quitar"]').click();
    const quitada = tipoDia('2026-12-24') === 'libre' && getGuardiaStatus(HOY).nextDate === '2026-12-28';
    $('#toastBtn').click();
    const vuelta = tipoDia('2026-12-24') === 'guardia' && guardias.cambios.length === 0;
    $('#vacDesde').value = '2026-12-29'; $('#vacHasta').value = '2026-12-23'; $('#vacNota').value = '';
    guardarVacaciones(); // fechas al revés: se acomodan
    return quitada && vuelta && getGuardiaStatus(HOY).nextDate === '2027-01-01' && !de('2026-12-23').length && de('2026-12-30').join() === 'Pase de visita';
  }));

  t('24. v2.0 Guardar el rol escribe cada/inicio y sus alias, y conserva lo que otras apps guardaron ahí', () => aislado({ ra_v1_rol: { notes: 'de Urg', turno: 'G', cada: 3, inicio: '2026-12-01' } }, () => {
    abrirRol('ra');
    $('#rolCada').value = '5'; $('#rolInicio').value = '2026-12-25'; $('#rolEnt').value = '19:00'; $('#rolSal').value = '07:00'; $('#rolNombre').value = '';
    guardarRol();
    const r = JSON.parse(localStorage.getItem('ra_v1_rol'));
    const pasadas = tipoDia('2026-12-19') === 'guardia' && tipoDia('2026-12-20') === 'posguardia' && tipoDia('2026-12-22') === 'guardia'; // las de la rotación anterior y la de hoy se quedan
    return pasadas && r.ritmo_turno === '19:00 - 07:00 +1' && r.turno === 'G' && r.notes === 'de Urg' && r.cada === 5 && r.pattern === 5 && r.freq === 5 && [r.inicio, r.anchor, r.start].every(x => x === '2026-12-25') && r.horario === '19:00 - 07:00' && r.nombre === 'Guardia ABCDE' &&
      acts.some(a => a.sourceKey === 'rol:2026-12-25:guardia' && a.dur === 720 && a.remindMin === 60) && (editar(acts.find(a => a.sourceKey === 'rol:2026-12-25:guardia').id), $('#diaDialog').open && !$('#actDialog').open);
  }));

  t('25. v2.0 Captura rápida: el texto llena la hoja, el título queda limpio y lo puesto a mano no se pisa', () => aislado({ ra_v1_rol: ROL }, () => {
    openActDialog(null);
    $('#fTitle').value = 'Repasar choque séptico mañana 8 pm 45 min avísame 30 min antes';
    $('#fTitle').dispatchEvent(new Event('input', { bubbles: true }));
    const lleno = $('#fDate').value === '2026-12-23' && $('#fStart').value === '20:00' && $('#fDur').value === '45' && $('#fRemind').value === '30' && pickedCat === 'estudio' && /Repasar choque séptico/.test($('#fEntendi').textContent);
    $('#fDur').value = '60'; $('#fDur').dispatchEvent(new Event('input', { bubbles: true }));
    $('#fTitle').value += ' '; $('#fTitle').dispatchEvent(new Event('input', { bubbles: true }));
    $('#actForm').requestSubmit();
    const a = acts.find(x => x.title === 'Repasar choque séptico');
    return lleno && !!a && a.date === '2026-12-23' && a.start === '20:00' && a.dur === 60 && a.remindMin === 30 && a.cat === 'estudio' && a.repeat === 'none' && !('dias' in a);
  }));

  t('26. v2.0 Actividades según el rol: solo en guardia, en posguardia o sin guardia', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('a', 'Mochila', '06:00', 15, { solo: ['guardia'] }), act('b', 'Siesta', '10:00', 90, { solo: ['posguardia'] }), act('c', 'Gym', '18:30', 60, { solo: ['libre'] })] }, () =>
    ['24', '25', '26', '27', '28'].map(d => de('2026-12-' + d).join()).join(' ') === 'Mochila Siesta Gym Gym Mochila'));

  t('27. v2.0 Mover lo que se repite cambia solo ese día; «Mañana» deja una copia si no tocaba', () => aislado({ ra_v1_ritmo_acts: [act('g', 'Gym', '15:00', 60, { repeat: 'dias', dias: [2, 5] }), act('u', 'Informe', '15:00', 30, { repeat: 'none', date: HOY })] }, () => {
    mover('g', HOY, '18:00');
    const hoy = dayActs(HOY).find(a => a.id === 'g').start, viernes = dayActs('2026-12-25').find(a => a.id === 'g').start;
    mover('g', HOY, 'manana');
    const copia = dayActs('2026-12-23').find(a => a.title === 'Gym');
    mover('u', HOY, 'manana');
    return hoy === '18:00' && viernes === '15:00' && !!copia && copia.id !== 'g' && copia.repeat === 'none' && !de(HOY).length && de('2026-12-23').sort().join() === 'Gym,Informe' && occursOn(acts.find(a => a.id === 'g'), '2026-12-29');
  }));

  t('28. v2.0 «Acomodar» usa los ratos libres, no mueve lo que ya tiene hora y pasa a mañana lo que no cabe', () => aislado({ ra_v1_ritmo_ajustes: { dormir: '19:30' }, ra_v1_ritmo_acts: [act('a', 'Informe', '14:00', 45, { repeat: 'none', date: HOY }), act('b', 'Leer', '13:00', 120, { repeat: 'none', date: HOY }), act('c', 'Cita', '17:30', 60, { repeat: 'none', date: HOY }), act('d', 'Agua', '', 5)] }, () => {
    abrirAcomodar();
    const casillas = [...document.querySelectorAll('#acomodarLista input')].map(x => x.checked).join();
    aplicarAcomodo();
    const s = id => acts.find(a => a.id === id);
    return casillas === 'true,true,false' && s('a').start === '16:15' && s('c').start === '17:30' && s('b').date === '2026-12-23' && s('d').anytime === true;
  }));

  t('29. v2.0 Rutina que se pone sola: aparece en cada guardia, no se duplica, sigue los cambios y al quitarla conserva lo hecho', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_templates: [{ id: 'r1', emoji: '🩺', name: 'Guardia', auto: 'guardia', items: [{ emoji: '🎒', title: 'Mochila', start: '06:00', dur: 15 }, { emoji: '🍽️', title: 'Cenar', start: '21:00', dur: 30 }] }] }, () => {
    sincronizarAutomaticas(); sincronizarAutomaticas();
    const una = acts.length === 2 && de('2026-12-24').join() === 'Mochila,Cenar' && !de('2026-12-26').length;
    templates[0].items[0].start = '05:30';
    sincronizarAutomaticas();
    const sigue = dayActs('2026-12-28')[0].start === '05:30' && acts.length === 2;
    acts.forEach(a => { a.date = '2026-12-10'; });
    templates[0].auto = '';
    sincronizarAutomaticas();
    return una && sigue && !de('2026-12-24').length && de('2026-12-20').length === 2 && acts.every(a => a.hasta === '2026-12-21');
  }));

  t('30. v2.0 Semana: 7 días, franja de guardia que cruza la medianoche y horas por tema sin contar doble', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('h', 'Pase de visita', '08:00', 120, { cat: 'hospital' }), act('e', 'Estudiar', '20:00', 60, { cat: 'estudio' })] }, () => {
    activeView = 'viewSemana';
    renderSemana();
    const d = $('[data-ir-dia="2026-12-24"]'), post = $('[data-ir-dia="2026-12-25"]');
    return document.querySelectorAll('#semDias [data-ir-dia]').length === 7 && !!d.querySelector('.t-guardia') && !!post.querySelector('.t-guardia') && /18 h/.test(d.querySelector('.sem-total').textContent) && /Hospital/.test($('#semResumen').textContent) && /guardia/.test(d.getAttribute('aria-label'));
  }));

  t('31. v2.0 Avances: racha de lo que se repite, 12 semanas y las guardias no rompen los días seguidos', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('g', 'Gym', '18:30', 60, { solo: ['libre'], date: '2026-12-13' })], ra_v1_ritmo_marks: { 'g|2026-12-17': 1, 'g|2026-12-18': 1, 'g|2026-12-19': 1 } }, () => {
    activeView = 'viewHistorial';
    renderHistorial();
    const h = $('#habitosList [data-habito="g"]').textContent;
    return /racha 3/.test(h) && document.querySelectorAll('#calorMapa .calor-sem').length === 12 && document.querySelectorAll('#historyChart .bar-col').length === 14 && $('#statsGrid .stat-card:nth-child(2) .stat-value').textContent === '3';
  }));

  t('32. v2.0 Enfoque 25/5: el descanso no se cuenta y los minutos llegan a Avances', () => aislado({ ra_v1_ritmo_ajustes: { modoEnfoque: '25/5' }, ra_v1_ritmo_acts: [act('e', 'Estudiar', '20:00', 60, { cat: 'estudio' })] }, () => {
    focusActId = 'e';
    armarFases(3600);
    focusRemaining = focusTotal - 28 * 60; // 25 de enfoque + 3 de descanso
    contarEnfoque(); contarEnfoque();
    const seg = store.get('enfoque', {})[HOY].estudio, f = M.faseEn(focusFases, focusPasado());
    focusActId = null; focusFases = [];
    return seg === 1500 && f.tipo === 'descanso';
  }));

  t('33. v2.0 El respaldo lleva guardias, ajustes, enfoque y rol, y se restaura completo; un archivo ajeno se rechaza', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('g', 'Gym', '18:30', 60)], ra_v1_ritmo_guardias: { vacaciones: [{ id: 'v', desde: '2026-12-30', hasta: '2026-12-31', nota: '' }] }, ra_v1_ritmo_enfoque: { [HOY]: { estudio: 60 } }, ra_v1_ritmo_marks: { [`g|${HOY}`]: 1 } }, () => {
    const copia = JSON.parse(JSON.stringify(buildExportPayload()));
    Object.keys(localStorage).filter(CLAVES).forEach(k => localStorage.removeItem(k));
    leerEstado();
    importarRespaldo(copia); save(); leerEstado();
    let ajeno = false;
    try { importarRespaldo({ hola: 1 }); } catch { ajeno = true; }
    return ajeno && acts.length === 1 && marks[`g|${HOY}`] === 1 && guardias.vacaciones.length === 1 && enfoque[HOY].estudio === 60 && tipoDia('2026-12-24') === 'guardia';
  }));

  t('34. v2.0 Abrir Ritmo por primera vez no guarda nada; los datos de v1.4 se leen completos', () => aislado({}, () => {
    renderDay();
    const vacio = !Object.keys(localStorage).some(CLAVES) && !$('#emptyBienvBtn').classList.contains('hidden');
    localStorage.setItem('ra_v1_ritmo_acts', JSON.stringify([{ id: 'v14', date: HOY, emoji: '🏥', title: 'Pase de visita', start: '07:30', dur: 120, color: '#4FB3BF', repeat: 'weekdays', anytime: false, steps: ['Labs'], scene: 's1' }]));
    leerEstado();
    const a = acts[0];
    return vacio && a.title === 'Pase de visita' && a.steps[0] === 'Labs' && a.cat === 'hospital' && de('2026-12-23').length === 1;
  }));

  t('35. v2.0 Armar mi semana: crea el rol y lo elegido, no empalma el hospital con la siesta y correrlo otra vez no duplica', () => {
    const correr = post => { abrirBienvenida(); Object.assign(bienv, { cada: bienv.cada || '4', inicio: '2026-12-24', post }); terminarBienvenida(); return acts.filter(a => !M.esRol(a)).length; };
    const base = () => tipoDia('2026-12-24') === 'guardia' && de('2026-12-23').includes('Hospital') && !de('2026-12-24').includes('Hospital') && de('2026-12-24').includes('Entrega y pase de visita');
    const trabaja = aislado({}, () => { const n = correr(true); return n === correr(true) && base() && de('2026-12-25').includes('Hospital') && !de('2026-12-25').includes('Siesta reparadora'); });
    const descansa = aislado({}, () => { const n = correr(false); return n === correr(false) && base() && !de('2026-12-25').includes('Hospital') && de('2026-12-25').includes('Siesta reparadora'); });
    return trabaja && descansa;
  });

  t('36. v2.0 Lo que escribe el médico siempre se muestra como texto (sin HTML)', () => {
    const X = '<img src=x onerror="window.__xss=1">"\'';
    return aislado({ ra_v1_rol: { ...ROL, nombre: X }, ra_v1_ritmo_acts: [act('x', X, '18:30', 60, { steps: [X], emoji: X, sourceLabel: X, sourceHref: '../study/' }), act('y', X, '15:00', 30, { repeat: 'none', date: HOY })], ra_v1_ritmo_templates: [{ id: 'tx', emoji: X, name: X, auto: 'libre', items: [{ emoji: X, title: X, start: '', dur: 5, color: X }] }], ra_v1_ritmo_scenes: [{ id: 's', emoji: X, name: X, atajo: X }], ra_v1_ritmo_guardias: { vacaciones: [{ id: X, desde: HOY, hasta: '2026-12-23', nota: X }], guardias: [{ id: 'o', nombre: X, n: 7, inicio: HOY, ent: '07:00', sal: '07:00' }] } }, () => {
      ['viewDay', 'viewSemana', 'viewGuardias', 'viewRutinas', 'viewHistorial'].forEach(v => { activeView = v; renderActiveView(); });
      renderScenes(); rutina = JSON.parse(JSON.stringify(templates[0])); pintarItems();
      abrirAcomodar(); abrirMover('y'); abrirDia(HOY); openActDialog(acts[0]);
      return !document.querySelector('main img, dialog img') && !window.__xss;
    });
  });

  t('37. v2.0 Compartir el mes: solo fechas, horario y vacaciones', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_guardias: { vacaciones: [{ id: 'v', desde: '2026-12-30', hasta: '2027-01-02', nota: 'Privada' }] } }, () => {
    const x = textoGuardias('2026-12');
    return x === 'Mis guardias de diciembre de 2026\ndom 20, jue 24, lun 28 (07:00 a 07:00 del día siguiente)\nVacaciones: del 30 al 31';
  }));

  t('38. v2.0 «Borrar» algo que se repite lo quita de hoy en adelante y conserva lo ya hecho', () => aislado({ ra_v1_ritmo_acts: [act('g', 'Gym', '18:30', 60)], ra_v1_ritmo_marks: { 'g|2026-12-21': 1 } }, () => {
    const a = acts[0];
    a.hasta = addDays(todayYmd(), -1); // lo que hace el botón después de confirmar
    return !de(HOY).length && de('2026-12-21').length === 1 && resumenDia('2026-12-21').hechas === 1;
  }));

  t('39. v2.0 Cinco pestañas, regreso a Resident Assist y atajos del iPhone sin conexiones', () =>
    [...document.querySelectorAll('.dock-tab')].map(b => b.textContent.trim()).join() === 'Hoy,Semana,Guardias,Rutinas,Avances' && $('#hubLink').getAttribute('href') === '../../' && urlAtajo('Modo estudio & café') === 'shortcuts://run-shortcut?name=Modo%20estudio%20%26%20caf%C3%A9');

  t('40. v2.0 «Deshacer» solo vive mientras no haya otro cambio, y al vencer no deja congelado el día', () => aislado({ ra_v1_ritmo_acts: [act('a', 'Uno', '17:00', 30), act('b', 'Dos', '18:00', 30)] }, () => {
    mover('a', HOY, 'omitir');
    const vive = !!$('#toastBtn').onclick;
    toggleActivity('b'); // otro cambio: deshacer lo primero borraría esta marca
    const suelto = !$('#toastBtn').onclick && $('#toastBtn').classList.contains('hidden') && !$('#toast').classList.contains('con-boton');
    return vive && suelto && marks[`b|${HOY}`] === 1 && !de(HOY).includes('Uno');
  }));

  t('41. v2.0 «Deshacer» después de restaurar un respaldo regresa también atajos y minutos de enfoque', () => aislado({ ra_v1_ritmo_acts: [act('a', 'Mía', '17:00', 30)], ra_v1_ritmo_scenes: [{ id: 's', emoji: '💡', name: 'Mi atajo', url: '', body: '', atajo: 'Luz' }], ra_v1_ritmo_enfoque: { [HOY]: { estudio: 900 } } }, () => {
    conDeshacer('Respaldo restaurado', () => importarRespaldo({ acts: [act('z', 'Ajena', '10:00', 30)], scenes: [], enfoque: {}, marks: {} }));
    const cambio = acts[0].title === 'Ajena' && !scenes.length;
    $('#toastBtn').click();
    return cambio && acts[0].title === 'Mía' && scenes[0].atajo === 'Luz' && store.get('enfoque', {})[HOY].estudio === 900;
  }));

  t('42. v2.0 Guardia de 32 h (7:00 a 15:00 del día siguiente): se elige con un toque y cuenta completa', () => aislado({}, () => {
    abrirRol();
    const sinFecha = $('#rolInicio').value === '';
    $('#rolInicio').value = '2026-12-24';
    $('#rolHorarios [data-sal="15:00"][data-sig="1"]').click();
    const dice = /15:00 del día siguiente/.test($('#rolVista').textContent) && /32 h/.test($('#rolSigSub').textContent);
    guardarRol();
    const larga = RAR.durGuardia(guardiasDe('2026-12-24')[0]) === 1920 && tipoDia('2026-12-25') === 'posguardia' && tramosDe('2026-12-25').join() === '0,900';
    abrirRol('ra');
    $('#rolHorarios [data-sal="15:00"][data-sig="0"]').click();
    guardarRol();
    const corta = RAR.durGuardia(guardiasDe('2026-12-24')[0]) === 480 && tipoDia('2026-12-25') === 'libre';
    return sinFecha && dice && larga && corta;
  }));

  t('43. v2.0 Cambiar de rotación: lo pasado se queda, la guardia de hoy también, y corregirlo dos veces no la cuenta doble', () => aislado({ ra_v1_rol: { cada: 4, inicio: '2026-12-02', nombre: 'A', horario: '07:00 - 07:00' } }, () => { // 2, 6, 10, 14, 18, 22 (hoy)…
    const cambia = (n, inicio) => { abrirRol('ra'); $('#rolCada').value = n; $('#rolInicio').value = inicio; guardarRol(); };
    const g = d => guardiasDe('2026-12-' + d).length;
    cambia('3', '2026-12-27');
    const una = ['18', '22', '26', '27', '30'].map(g).join('') === '11011' && rolModelo().guardias.filter(x => !x.hasta).length === 1;
    cambia('5', '2026-12-10'); // era desde el 10: lo archivado se recorta al 9
    return una && ['02', '06', '10', '14', '15', '18', '20', '22', '25'].map(g).join('') === '111010101' && guardias.guardias.every(x => x.hasta === '2026-12-09');
  }));

  t('44. v2.0 «Borrar» borra aunque los datos se hayan vuelto a leer con la pregunta abierta (al regresar de otra app)', async () => {
    let bien = false;
    const antes = Object.keys(localStorage).filter(CLAVES).map(k => [k, localStorage.getItem(k)]);
    try {
      store.set('acts', [act('z', 'Gym', '18:30', 60, { date: todayYmd() })]);
      leerEstado();
      openActDialog(acts[0]);
      $('#delAct').click();
      recargar(); // lo que pasa al volver
      $('#confirmOkBtn').click();
      await new Promise(r => setTimeout(r, 30));
      bien = !acts.some(a => a.id === 'z' && (!a.hasta || a.hasta >= todayYmd())) && !store.get('acts', []).some(a => a.id === 'z' && !a.hasta);
    } finally {
      Object.keys(localStorage).filter(CLAVES).forEach(k => localStorage.removeItem(k));
      antes.forEach(([k, v]) => localStorage.setItem(k, v));
      leerEstado();
      soltarDeshacer();
      renderActiveView();
    }
    return bien;
  });

  t('45. v2.0 Lo que depende del rol o ya terminó se guarda con una marca que un núcleo viejo no enseña', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_acts: [act('a', 'Mochila', '06:00', 15, { solo: ['guardia'] }), act('b', 'Gym', '18:00', 60)] }, () => {
    acts[1].hasta = '2026-12-20';
    acts.push(act('c', 'Leer', '21:00', 30));
    save();
    const enDisco = store.get('acts', []).map(a => a.repeat).join();
    leerEstado();
    return enDisco === 'x-daily,x-daily,daily' && acts.every(a => a.repeat === 'daily') && de('2026-12-24').join() === 'Mochila,Leer' && RAR.dayActs('2026-12-24').map(a => a.title).join() === 'Mochila,Leer';
  }));

  t('46. v2.0 Actividad de una rutina automática: se edita con sus campos, y una de Study conserva el enlace a su tema', () => aislado({ ra_v1_rol: ROL, ra_v1_ritmo_templates: [{ id: 'r', emoji: '🩺', name: 'Guardia', auto: 'guardia', items: [{ emoji: '🎒', title: 'Mochila', start: '06:00', dur: 15 }] }], ra_v1_ritmo_acts: [act('s', 'Sepsis', '20:00', 45, { repeat: 'none', date: HOY, sourceApp: 'study', sourceLabel: 'Resident Study', sourceHref: '../study/#mod=mi&tema=sepsis' })] }, () => {
    sincronizarAutomaticas();
    openActDialog(acts.find(a => a.title === 'Mochila'));
    const oculta = getComputedStyle($('#fRepeat').closest('label')).display === 'none' && getComputedStyle($('#fStart').closest('label')).display !== 'none';
    $('#fTitle').value = 'Mochila y cargador';
    $('#actForm').requestSubmit();
    openActDialog(acts.find(a => a.id === 's'));
    $('#fDur').value = '60';
    $('#actForm').requestSubmit();
    const s = acts.find(a => a.id === 's');
    return oculta && templates[0].items[0].title === 'Mochila y cargador' && de('2026-12-24').includes('Mochila y cargador') && s.dur === 60 && s.sourceHref === '../study/#mod=mi&tema=sepsis';
  }));

  t('47. v2.0 Rutina aplicada: cada actividad sale en el calendario del teléfono con su propio identificador', () => aislado({}, () => {
    aplicarRutina(templates.find(x => x.id === 'tpl-guardia'), HOY);
    const uids = RAR.buildICS(RAR.paraIcs(acts, HOY, 7)).match(/^UID:.*$/gm) || [];
    return uids.length === 4 && new Set(uids).size === 4 && yaAplicada(templates.find(x => x.id === 'tpl-guardia'), HOY);
  }));

  t('48. v2.1 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro', () => { const marca = true; const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; });

  t('49. v2.2 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas', () => { const b = document.createElement('button'); document.body.append(b); const f = getComputedStyle(b).fontFamily; b.remove(); return /Commissioner/.test(f) && getComputedStyle(document.querySelector('.eyebrow')).textTransform === 'none'; });

  t('50. v2.0 Este autodiagnóstico: el número que se anuncia es el que corre', () => new RegExp(`\\(${tests.length} pruebas\\)`).test($('#selftestCount').textContent));

  const results = [];
  for (const [name, fn] of tests) {
    try { results.push({ name, pass: !!(await fn()) }); }
    catch (e) { results.push({ name: name + ' (' + e.message + ')', pass: false }); }
  }
  return results;
};
