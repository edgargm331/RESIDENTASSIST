// Ritmo v2.0 de punta a punta, a 390 px y con reloj simulado (martes 22 dic 2026, 16:10 en la Ciudad de México), como lo usa el médico:
// tocando botones y escribiendo. Los casos corren de cuatro en cuatro, cada uno en su propio teléfono (contexto) nuevo.
// Uso: node pruebas/e2e_ritmo_v20.cjs   (BASE=http://localhost:8111; RA_BROWSER=webkit para el motor de Safari; SOLO=3,5)
const { launch, motor } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
const HOY = '2026-12-22';
let pass = 0, fail = 0;

const act = (id, title, start, dur, x) => ({ id, date: '2026-12-01', emoji: '✨', title, start, dur, anytime: !start, repeat: 'daily', steps: [], scene: '', color: '#7C6FF0', remindMin: 15, ...x });
const ROL = { cada: 4, inicio: '2026-12-20', nombre: 'Guardia ABCD', horario: '07:00 - 07:00' };
const ACTS = [act('h', 'Pase de visita', '07:30', 120, { repeat: 'weekdays', cat: 'hospital' }), act('i', 'Informe', '14:00', 30, { repeat: 'none', date: HOY }), act('c', 'Comer', '15:00', 30), act('g', 'Gym', '18:30', 60), act('a', 'Agua', '', 5)];

async function telefono(b, datos, o = {}) {
  const ctx = await b.newContext({ viewport: { width: o.ancho || 390, height: 844 }, timezoneId: 'America/Mexico_City', locale: 'es-MX', serviceWorkers: o.sw ? 'allow' : 'block', acceptDownloads: true });
  await ctx.route('**/*', (r) => (r.request().url().startsWith(BASE + '/') ? r.continue() : r.abort()));
  if (!o.relojReal) await ctx.clock.install({ time: new Date('2026-12-22T16:10:00-06:00') }); // uno por teléfono: WebKit no acepta dos
  const errs = [];
  const abrir = async (ruta = '/apps/ritmo/') => {
    const p = await ctx.newPage();
    p.setDefaultTimeout(15000);
    p.on('pageerror', (e) => errs.push(e.message));
    p.on('dialog', (d) => { errs.push('diálogo nativo: ' + d.message()); d.dismiss(); });
    await p.goto(BASE + ruta, { timeout: 30000 });
    return p;
  };
  await ctx.addInitScript((d) => { if (localStorage.getItem('__e2e')) return; localStorage.setItem('__e2e', '1'); Object.entries(d).forEach(([k, v]) => localStorage.setItem(k, JSON.stringify(v))); }, datos || {});
  return { ctx, abrir, p: await abrir(), errs };
}
const ls = (p, k) => p.evaluate((x) => JSON.parse(localStorage.getItem(x) || 'null'), k);
const txt = (p, s) => p.evaluate((x) => (document.querySelector(x) || { innerText: '' }).innerText.replace(/\s+/g, ' ').trim(), s);
const ir = (p, v) => p.click(`.dock-tab[data-view="${v}"]`);

const CASOS = {
  1: ['Teléfono nuevo: abrir no guarda nada, y «Armar mi semana» deja el rol, el hospital y las rutinas puestos', async (b, ok) => {
    const { p, errs } = await telefono(b);
    ok('abrir Ritmo no guarda nada', (await p.evaluate(() => Object.keys(localStorage).filter((k) => /ritmo|rol/.test(k)).length)) === 0);
    await p.click('#emptyBienvBtn');
    ok('sin elegir no deja seguir', await p.isDisabled('#bienvSig'));
    await p.click('#bienvCuerpo [data-cada="4"]');
    ok('pide la fecha de la próxima guardia, no la supone', (await p.inputValue('#bInicio')) === '' && await p.isDisabled('#bienvSig'));
    await p.fill('#bInicio', '2026-12-24');
    await p.click('#bienvSig'); await p.click('#bienvSig'); await p.click('#bienvSig');
    const rol = await ls(p, 'ra_v1_rol');
    ok('queda el rol que comparten las especialidades', rol.cada === 4 && rol.inicio === '2026-12-24' && rol.pattern === 4 && rol.anchor === '2026-12-24', JSON.stringify(rol));
    const jueves = await txt(p, '[data-ir-dia="2026-12-24"]'), miercoles = await txt(p, '[data-ir-dia="2026-12-23"]'), viernes = await txt(p, '[data-ir-dia="2026-12-25"]');
    ok('la semana muestra guardia, posguardia y hospital donde toca', /Guardia/.test(jueves) && /Posguardia/.test(viernes) && /Hospital/.test(miercoles) && !/Hospital/.test(jueves), jueves);
    await p.click('[data-ir-dia="2026-12-24"]');
    ok('en la guardia están su rutina y su aviso', /Entrega y pase de visita/.test(await txt(p, '#viewDay')) && /Día de guardia/.test(await txt(p, '#guardiaBanner')));
    return errs;
  }],
  2: ['El rol capturado en TyO aparece en Ritmo y en el Hub', async (b, ok) => {
    const TYO = { v: 1, guardias: [{ id: 'g1', nombre: 'Guardia A-D', nombreAuto: true, n: 4, inicio: '2026-12-23', ent: '07:00', sal: '07:00', color: 'oro', icono: 'joint' }], vacaciones: [{ id: 'v1', desde: '2026-12-31', hasta: '2027-01-02', nota: 'Playa' }], cambios: [{ id: 'c1', fecha: '2026-12-27', gid: 'g1', tipo: 'quitar' }], notas: [], ajustes: { primerDia: 1, numSemana: false, finesLibres: true } };
    const { p, abrir, errs } = await telefono(b, { tyo_rol_v60: TYO, ra_v1_ritmo_acts: ACTS });
    ok('Hoy dice cuándo es la próxima', /Próxima guardia: mié 23 dic \(mañana\)/.test(await txt(p, '#guardiaBanner')), await txt(p, '#guardiaBanner'));
    await ir(p, 'viewGuardias');
    ok('respeta vacaciones y cambios de TyO', (await p.locator('#monthGrid .is-guardia').count()) === 1 && (await p.locator('#monthGrid .is-vacaciones').count()) === 1 && /De TyO Assist/i.test(await txt(p, '#rolLista')) && /Playa/.test(await txt(p, '#rolLista')));
    const hub = await abrir('/');
    await hub.waitForFunction(() => /Ritmo hoy/.test((document.getElementById('hub-ritmo-title') || {}).textContent || ''));
    ok('el Hub también lo ve', /2026-12-23/.test(await hub.evaluate(() => document.getElementById('hub-ritmo-title').textContent)));
    ok('no se escribió nada en el rol de TyO', JSON.stringify(await ls(p, 'tyo_rol_v60')) === JSON.stringify(TYO));
    return errs;
  }],
  3: ['Captura rápida: escribir una frase crea la actividad en su día, y se puede deshacer', async (b, ok) => {
    const { p, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS, ra_v1_rol: ROL });
    await p.click('#fab');
    await p.fill('#fTitle', 'Repasar choque séptico mañana 8 pm 45 min');
    ok('dice qué entendió', /Repasar choque séptico · mañana · 20:00 · 45 min/.test(await txt(p, '#fEntendi')), await txt(p, '#fEntendi'));
    await p.click('#actForm button[type="submit"]');
    ok('avisa para qué día quedó', /Creada para mañana/.test(await txt(p, '#toast')), await txt(p, '#toast'));
    await p.click('[data-day="2026-12-23"]');
    ok('está el miércoles a las 20:00', /Repasar choque séptico 20:00 • 45 min|Repasar choque séptico 20:00 45 min/.test(await txt(p, '#daySections')), (await txt(p, '#daySections')).slice(0, 200));
    await p.click('#fab');
    await p.fill('#fTitle', 'Correr lunes, miércoles y viernes 6 am cuando no tenga guardia');
    await p.click('#actForm button[type="submit"]');
    const a = (await ls(p, 'ra_v1_ritmo_acts')).find((x) => x.title === 'Correr');
    ok('repetición y rol salen de la frase', a && a.repeat === 'x-dias' /* depende del rol: un núcleo viejo no lo enseña */ && a.dias.join() === '1,3,5' && a.solo.join() === 'libre' && a.start === '06:00', JSON.stringify(a));
    await p.click('#toastBtn');
    ok('«Deshacer» la quita', !(await ls(p, 'ra_v1_ritmo_acts')).some((x) => x.title === 'Correr'));
    return errs;
  }],
  4: ['Lo que quedó pendiente: acomodar, mover una y «Ya lo hice»', async (b, ok) => {
    const { p, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS });
    ok('separa lo pendiente de lo que sigue', /QUEDÓ PENDIENTE/i.test(await txt(p, '#daySections')) && /Siguiente/i.test(await txt(p, '#nowCard')) && /Gym/.test(await txt(p, '#nowCard')));
    await p.click('[data-acomodar]');
    const filas = await p.evaluate(() => [...document.querySelectorAll('#acomodarLista label')].map((l) => l.querySelector('input').checked + ' ' + l.innerText.replace(/\s+/g, ' ')));
    ok('propone horas en ratos libres y no toca el pase de visita', /true .*Informe 16:15 a 16:45/.test(filas.join('|')) && /false .*Pase de visita/.test(filas.join('|')), filas.join(' | '));
    await p.click('#acomodarOk');
    ok('quedan con su hora nueva', /Informe/.test(await txt(p, '#nowCard')), await txt(p, '#nowCard'));
    await p.click('#toastBtn');
    ok('«Deshacer» regresa todo', (await ls(p, 'ra_v1_ritmo_acts')).find((x) => x.id === 'i').start === '14:00');
    await p.click('[data-mover="i"]');
    await p.click('#moverOpciones [data-a="manana"]');
    ok('mover a mañana', (await ls(p, 'ra_v1_ritmo_acts')).find((x) => x.id === 'i').date === '2026-12-23');
    await p.click('[data-ya-lo-hice]');
    const m = await ls(p, 'ra_v1_ritmo_marks');
    ok('«Ya lo hice» marca lo pendiente de un toque', m['h|2026-12-22'] === 1 && m['c|2026-12-22'] === 1 && !m['g|2026-12-22'], JSON.stringify(m));
    return errs;
  }],
  5: ['Guardias: cambiar una, cubrir otra, vacaciones y editar el rol', async (b, ok) => {
    const { p, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS, ra_v1_rol: { ...ROL, notes: 'de Urg' } });
    await ir(p, 'viewGuardias');
    await p.click('[data-pick-day="2026-12-24"]');
    await p.click('#diaOpciones [data-tipo="quitar"]');
    ok('«No voy a esta guardia» la quita y corrige la próxima', /lunes 28 de diciembre/i.test(await txt(p, '#rolProxima')), await txt(p, '#rolProxima'));
    await p.click('[data-pick-day="2026-12-26"]');
    await p.click('#diaOpciones [data-tipo="agregar"]');
    ok('«Cubro guardia» la agrega', (await p.locator('[data-pick-day="2026-12-26"].is-guardia').count()) === 1 && /sábado 26/i.test(await txt(p, '#rolProxima')));
    await p.click('#rolLista [data-vac-nueva]');
    await p.fill('#vacDesde', '2026-12-28'); await p.fill('#vacHasta', '2026-12-31'); await p.fill('#vacNota', 'Fin de año');
    await p.click('#vacForm button[type="submit"]');
    ok('las vacaciones quitan la guardia del 28', (await p.locator('[data-pick-day="2026-12-28"].is-vacaciones').count()) === 1 && /Fin de año/.test(await txt(p, '#rolLista')));
    await p.click('[data-rol-editar="ra"]');
    await p.click('#rolCadaChips [data-cada="3"]'); await p.fill('#rolInicio', '2026-12-23');
    await p.click('#rolForm button[type="submit"]');
    const r = await ls(p, 'ra_v1_rol');
    ok('editar el rol conserva lo que guardó otra especialidad', r.cada === 3 && r.freq === 3 && r.inicio === '2026-12-23' && r.notes === 'de Urg', JSON.stringify(r));
    await ir(p, 'viewDay'); await p.click('[data-day="2026-12-23"]');
    ok('la guardia aparece en su día con aviso de 1 h', (await ls(p, 'ra_v1_ritmo_acts')).some((a) => a.sourceKey === 'rol:2026-12-23:guardia' && a.remindMin === 60));
    return errs;
  }],
  6: ['Rutinas: crear una, que se ponga sola en guardia y editarla', async (b, ok) => {
    const { p, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS, ra_v1_rol: ROL });
    await ir(p, 'viewRutinas');
    await p.click('#newRoutineBtn');
    await p.fill('#tName', 'Mi guardia');
    await p.fill('[data-item="0"] [data-c="title"]', 'Preparar mochila'); await p.fill('[data-item="0"] [data-c="start"]', '05:45');
    await p.click('#tAdd'); await p.fill('[data-item="1"] [data-c="title"]', 'Cenar algo caliente'); await p.fill('[data-item="1"] [data-c="start"]', '21:00');
    await p.click('#tAuto [data-auto="guardia"]');
    await p.click('#rutinaForm button[type="submit"]');
    ok('la tarjeta dice que se pone sola', /Mi guardia[\s\S]*Sola en tus guardias/.test(await txt(p, '#routinesList')));
    await ir(p, 'viewDay'); await p.click('[data-day="2026-12-24"]');
    ok('aparece el día de guardia', /Preparar mochila[\s\S]*Cenar algo caliente/.test(await txt(p, '#daySections')));
    await p.click('[data-day="2026-12-25"]');
    ok('y no el que sigue', !/Preparar mochila/.test(await txt(p, '#daySections')));
    await ir(p, 'viewRutinas');
    await p.locator('[data-apply-routine="tpl-estudio"]').click();
    ok('aplicar otra a mano la pone en el día elegido', /Bloque profundo 1/.test(await txt(p, '#viewDay')));
    return errs;
  }],
  7: ['Enfoque en ciclos: 25 min, descanso, y las horas llegan a Avances', async (b, ok) => {
    const { p, errs } = await telefono(b, { ra_v1_ritmo_acts: [act('e', 'Estudiar', '18:00', 60, { cat: 'estudio' })] });
    await p.click('#nowCard [data-focus="e"]');
    await p.click('#focusModos [data-modo="25/5"]');
    ok('empieza el primer ciclo', /Enfoque 1 de 3/.test(await txt(p, '#focusState')), await txt(p, '#focusState'));
    await p.clock.fastForward(25 * 60000 + 2000); // de golpe, como con la pantalla apagada
    ok('a los 25 min toca descanso', /Descanso/.test(await txt(p, '#focusState')) && /^04:5/.test(await txt(p, '#focusClock')), await txt(p, '#focusClock'));
    await p.clock.fastForward(10 * 60000);
    await p.click('#focusClose');
    const seg = (await ls(p, 'ra_v1_ritmo_enfoque'))[HOY].estudio;
    ok('cuenta 30 min de enfoque, sin el descanso', Math.abs(seg - 1800) <= 5, String(seg));
    await ir(p, 'viewHistorial');
    ok('Avances lo muestra', /0\.5 h/.test(await txt(p, '#statsGrid')), await txt(p, '#statsGrid'));
    return errs;
  }],
  8: ['Datos de v1.4: se ven completos, y un recordatorio puesto desde MG con Ritmo abierto no se pierde', async (b, ok) => {
    const v14 = [{ id: 'q1', date: '2026-12-10', emoji: '🏥', title: 'Pase de visita', start: '17:30', dur: 120, color: '#4FB3BF', repeat: 'weekdays', anytime: false, steps: ['Labs', 'Notas'], scene: 's1' }, { id: 'q2', date: HOY, emoji: '💧', title: 'Agua', start: '', dur: 15, color: '#4FB3BF', repeat: 'daily', anytime: true, steps: [], scene: '' }];
    const escenas = [{ id: 's1', emoji: '🌅', name: 'Buenos días', url: 'https://casa.example/api/webhook/x', body: '{}' }];
    const { p, abrir, errs } = await telefono(b, { ra_v1_ritmo_acts: v14, ra_v1_ritmo_marks: { 'q1|2026-12-21': 1 }, ra_v1_ritmo_scenes: escenas, ra_v1_ritmo_templates: [{ id: 'mia', emoji: '📌', name: 'Mi rutina', items: [{ emoji: '☕', title: 'Café', start: '08:00', dur: 10, color: '#F2A93B', anytime: false, steps: [], scene: '' }] }] });
    ok('sus actividades siguen ahí', /Pase de visita/.test(await txt(p, '#nowCard')) && /Agua/.test(await txt(p, '#daySections')));
    const mg = await abrir('/apps/mg/');
    await mg.evaluate(() => window.RARitmo.addEvent({ date: '2026-12-22', start: '20:00', dur: 30, title: 'Repasar guía desde MG', sourceApp: 'mg', sourceLabel: 'MG Assist', sourceHref: '../mg/' }));
    await p.waitForFunction(() => /Repasar guía desde MG/.test(document.getElementById('daySections').innerText));
    await p.click('[data-toggle="q2"]');
    const t = (await ls(p, 'ra_v1_ritmo_acts')).map((a) => a.title);
    ok('lo de MG y lo propio conviven al guardar', t.join() === 'Pase de visita,Agua,Repasar guía desde MG', t.join());
    ok('la dirección guardada de la escena no se borró', (await ls(p, 'ra_v1_ritmo_scenes'))[0].url === escenas[0].url);
    await ir(p, 'viewRutinas');
    ok('sus rutinas siguen ahí', /Mi rutina/.test(await txt(p, '#routinesList')));
    return errs;
  }],
  9: ['Sin internet: recarga, funciona y corre su autodiagnóstico', async (b, ok) => {
    if (motor === 'webkit') return null; // Playwright no deja probar el service worker en WebKit
    const { ctx, p, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS }, { sw: true, relojReal: true });
    await p.evaluate(() => navigator.serviceWorker.ready);
    await p.waitForFunction(async () => (await (await caches.open('ritmo-v2.1')).keys()).length >= 15);
    await ctx.setOffline(true);
    await p.reload();
    ok('abre sin red', /Hoy/.test(await txt(p, '#headerTitle')) && (await p.evaluate(() => typeof RitmoMotor === 'object' && typeof renderSemana === 'function')));
    const r = await p.evaluate(() => window.RITMO_SELF_TEST());
    ok('autodiagnóstico completo sin red', r.every((x) => x.pass), r.filter((x) => !x.pass).map((x) => x.name).join(' ; ') || r.length + ' pruebas');
    return errs;
  }],
  10: ['Pantallas de 320 y 390 px sin desbordes, y enlaces directos', async (b, ok) => {
    let todos = [];
    for (const ancho of [320, 390]) {
      const { p, abrir, errs } = await telefono(b, { ra_v1_ritmo_acts: ACTS, ra_v1_rol: ROL, ra_v1_ritmo_guardias: { vacaciones: [{ id: 'v', desde: '2026-12-30', hasta: '2027-01-03', nota: 'Una nota larga para ver que no se sale de su lugar en la pantalla' }], guardias: [{ id: 'o', nombre: 'Hospital General Regional de zona número 12', n: 7, inicio: '2026-12-27', ent: '08:00', sal: '20:00' }], cambios: [] } }, { ancho });
      const malos = [];
      const mide = async (que) => { const x = await p.evaluate(() => { const d = document.querySelector('dialog[open]'); return Math.max(document.documentElement.scrollWidth - innerWidth, d ? d.scrollWidth - d.clientWidth : 0); }); if (x > 0) malos.push(`${que} +${x}px`); };
      for (const v of ['viewDay', 'viewSemana', 'viewGuardias', 'viewRutinas', 'viewHistorial']) { await ir(p, v); await mide(v); }
      const hojas = [['viewDay', '#fab'], ['viewDay', '[data-acomodar]'], ['viewDay', '[data-mover]'], ['viewDay', '#ajustesBtn'], ['viewGuardias', '[data-rol-editar="ra"]'], ['viewGuardias', '[data-pick-day="2026-12-27"]'], ['viewGuardias', '[data-vac-nueva]'], ['viewRutinas', '[data-edit-routine]'], ['viewRutinas', '#saveDayRoutineBtn']];
      for (const [v, s] of hojas) { await ir(p, v); await p.locator(s).first().click(); await mide(s); await p.keyboard.press('Escape'); }
      ok(`${ancho} px: 5 pestañas y ${hojas.length} hojas sin desborde`, malos.length === 0, malos.join(', '));
      if (ancho === 390) {
        const q = await abrir('/apps/ritmo/#nueva=' + encodeURIComponent('Llamar al banco mañana 10 am'));
        ok('#nueva=… llena la hoja y no guarda sola', /Llamar al banco · mañana · 10:00/.test(await txt(q, '#fEntendi')) && !(await ls(q, 'ra_v1_ritmo_acts')).some((a) => /banco/.test(a.title)));
        const g = await abrir('/apps/ritmo/#guardias');
        ok('#guardias abre Guardias', (await txt(g, '#headerTitle')) === 'Guardias');
      }
      todos = todos.concat(errs);
    }
    return todos;
  }]
};

(async () => {
  const b = await launch(), t0 = Date.now();
  setTimeout(() => { console.log('\nSE PASÓ DE 5 MINUTOS: algo se quedó esperando.'); process.exit(1); }, 300000).unref();
  const cola = Object.entries(CASOS).filter(([n]) => !process.env.SOLO || process.env.SOLO.split(',').includes(n));
  await Promise.all(Array.from({ length: Number(process.env.JUNTAS) || 4 }, async () => {
    for (let c; (c = cola.shift());) {
      const [n, [titulo, fn]] = c, out = [`\n${n}. ${titulo}`], t1 = Date.now();
      const ok = (que, bien, det) => { if (bien) pass++; else fail++; out.push(`${bien ? '✅' : '❌'} ${que}${!bien && det ? '  — ' + String(det).slice(0, 400) : ''}`); };
      try {
        const errs = await fn(b, ok);
        if (errs) ok('sin errores de JavaScript ni diálogos nativos', errs.length === 0, errs.join(' ; ')); else out.push('(no aplica en este motor)');
      } catch (e) { ok('el caso terminó', false, e.message.split('\n').slice(0, 3).join(' ')); }
      console.log(out.join('\n') + `\n   (${Math.round((Date.now() - t1) / 1000)} s)`);
    }
  }));
  await b.close();
  console.log(`\nRitmo v2.0: ${pass}/${pass + fail} comprobaciones (${Math.round((Date.now() - t0) / 1000)} s, ${motor})`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
