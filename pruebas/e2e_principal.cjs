// Página principal del Recetario (v1.71; docs/PLAN-PAGINA-PRINCIPAL.md), como la usa un médico: del registro a la nota guardada.
// Cada recorrido va en su propio navegador limpio y corren 5 a la vez (cerca de 1 min en total). Solo pacientes ficticios.
// Uso: BASE=http://localhost:8111 node pruebas/e2e_principal.cjs [recorrido…]    (sin nombres, todos)
//   TODAS=1            las 90 herramientas en vez de 2 por app (tarda cerca de 1 min más)
//   RA_BROWSER=webkit  con el motor del iPhone (se saltan sininternet y muesca)
//   FOTOS=<carpeta>    guarda capturas de cada recorrido
// Lo que no necesita navegador (que cada botón exista en su app) lo vigila principal.test.cjs.
const fs = require('fs');
const os = require('os');
const path = require('path');
const { launch, motor } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111', FOTOS = process.env.FOTOS || '', PIN = '482913', WK = motor === 'webkit';
const IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
const recorridos = {}, salida = [];
let navegador, bien = 0, mal = 0;

/* ---------- Pasos que se repiten ---------- */
const pausa = (p, ms) => p.waitForTimeout(ms);
const seVe = (p, sel) => p.evaluate((s) => { const e = document.querySelector(s); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden'; }, sel);
const texto = (p, sel) => p.innerText(sel).catch(() => '');
const capas = (p) => p.evaluate(() => [...document.querySelectorAll('.pr-capa.abierta, .pr-velo.abierta, .modal-backdrop.open')].map((x) => x.id).join(','));
const dentro = (p, app) => p.frames().find((f) => f.url().includes('/apps/' + app + '/'));
const abierta = (p, app) => p.waitForFunction((a) => {
  const f = document.querySelector('#pr-marcos iframe.visible');
  return f && f.src.includes(a) && f.contentDocument && f.contentDocument.readyState === 'complete' && !document.getElementById('pr-espera');
}, app, { timeout: 20000 });
async function codigo(p) {
  await p.waitForSelector('#modal-recovery.open', { timeout: 40000 });
  if (!(await seVe(p, '#btn-rec-copy'))) throw new Error('falta botón Copiar código');
  await p.fill('#rec-confirm-4', (await p.textContent('#rec-code-display')).replace(/[^A-Z0-9]/gi, '').slice(-4));
  await p.click('#btn-rec-ack'); await pausa(p, 350);
}
async function registra(p, perfil, esp, nombre, cedula) {
  await p.goto(BASE + '/apps/receta/');
  await p.click(`[data-pr="rol"][data-r="${perfil}"]`);
  await p.click(`[data-pr="reg-esp"][data-e="${esp}"]`);
  await p.fill('#pr-r-nombre', nombre);
  if (cedula) await p.fill('#pr-r-cedula', cedula);
  await p.fill('#pr-r-pin', PIN); await p.fill('#pr-r-pin2', PIN); await p.click('#pr-r-ok');
  await codigo(p);
}
async function paciente(p, nombre, apellidos, edad, peso, alergia) {
  await p.click('[data-pr="nueva"]'); await pausa(p, 200);
  if (await p.isVisible('[data-pr="q-nuevo"]')) await p.click('[data-pr="q-nuevo"]');
  await p.fill('#pr-q-nom', nombre); await p.fill('#pr-q-ape', apellidos);
  if (await p.$('#pr-q-edad')) await p.fill('#pr-q-edad', String(edad));
  await p.fill('#pr-q-peso', String(peso));
  if (alergia) await p.click(`[data-pr="q-al"][data-al="${alergia}"]`);
  await p.click('#pr-q-form button[type="submit"]');
  await p.waitForSelector('#pr-consulta.abierta'); await pausa(p, 150);
}
async function entra(p) {
  await p.fill('#v-unlock-pin', PIN); await p.click('#btn-unlock-pin');
  await p.waitForFunction(() => document.body.classList.contains('pr-abierta') || !document.getElementById('vault-open-dash').classList.contains('hidden'), null, { timeout: 40000 });
  await pausa(p, 400);
}
const herramienta = async (p, app, i) => { await p.click(`#pr-consulta [data-pr="herr"][data-i="${i}"]`); await abierta(p, `/${app}/`); await pausa(p, 700); };
/* «Enviar» de la hoja «Esto es lo que va al Recetario», y se espera a que la página principal lo reciba */
async function envia(p, app, boton) {
  const f = dentro(p, app);
  await f.evaluate((x) => document.getElementById(x).click(), boton);
  await f.waitForFunction(() => { const b = document.getElementById('btn-receta-envio-send'); return !!b && b.getClientRects().length > 0 && !!b.onclick; }, null, { timeout: 15000 });
  await f.evaluate(() => document.getElementById('btn-receta-envio-send').click());
  await p.waitForFunction(() => !document.querySelector('#pr-panel.abierta'), null, { timeout: 15000 }); await pausa(p, 500);
}
const cierraExpediente = (p) => p.evaluate(() => document.getElementById('modal-expediente').classList.remove('open'));

/* ---------- Recorridos ---------- */
recorridos.registro = async ({ p, ok, foto }) => {
  await p.goto(BASE + '/apps/receta/?de=ig#registro=residente'); await pausa(p, 500);
  ok('El enlace con perfil empieza en la especialidad', /¿Cuál es tu especialidad\?/.test(await texto(p, '#pr-registro')));
  ok('Limpia el enlace y conserva ?de=', p.url().endsWith('/apps/receta/?de=ig'), p.url());
  const cabeza = await p.evaluate(async () => {
    const m = document.querySelector('link[rel=manifest]');
    return [document.title, (await (await fetch(m.href)).json()).name, document.querySelector('link[rel=apple-touch-icon]').getAttribute('href'), document.querySelector('meta[name=apple-mobile-web-app-title]').content];
  });
  ok('En la pantalla de inicio queda como Resident Assist', cabeza.join('|') === 'Resident Assist|Resident Assist|../../icon-180.png|Resident Assist', cabeza);
  await p.click('[data-pr="reg-esp"][data-e="gyo"]'); await pausa(p, 150); await p.click('[data-pr="reg-atras"]');
  ok('«Atrás» recuerda la especialidad', (await p.evaluate(() => (document.querySelector('#pr-registro [aria-pressed="true"]') || { dataset: {} }).dataset.e)) === 'gyo');
  await p.click('[data-pr="reg-esp"][data-e="gyo"]');
  const intenta = async (nombre, uno, dos) => { await p.fill('#pr-r-nombre', nombre); await p.fill('#pr-r-pin', uno); await p.fill('#pr-r-pin2', dos); await p.click('#pr-r-ok'); return texto(p, '#pr-r-error'); };
  ok('Pide el nombre, los 6 dígitos y que coincidan', /Escribe tu nombre/.test(await intenta('', PIN, PIN)) && /6 dígitos/.test(await intenta('Dra. Eva Prueba', '123', '123')) && /no coinciden/.test(await intenta('Dra. Eva Prueba', PIN, '111111')));
  await foto('alta'); await intenta('Dra. Eva Prueba', PIN, PIN); await codigo(p);
  ok('Entra a su página, con la app de su especialidad', /En GyO Assist/.test(await texto(p, '#pr-inicio')) && /Dra\. Prueba/.test(await texto(p, '#pr-inicio')), await texto(p, '#pr-inicio'));
  await p.goto(BASE + '/apps/receta/?x=2#registro=estudiante'); await pausa(p, 500); await entra(p);
  ok('Un enlace con otro perfil no se lo cambia a quien ya tiene cuenta', (await p.evaluate(() => localStorage.getItem('ra_v1_perfil_rol'))) === 'residente');
};

recorridos.avisos = async ({ ok }) => {
  for (const [ua, espera, nombre] of [[IPHONE, /primero ponla en tu pantalla de inicio/, 'En iPhone avisa que primero se agregue a la pantalla de inicio'], [IPHONE.replace('Safari/604.1', 'Instagram 340.0'), /Estás dentro de Instagram/, 'Dentro de Instagram pide abrirla en el navegador']]) {
    const c = await navegador.newContext({ viewport: { width: 390, height: 844 }, userAgent: ua, serviceWorkers: 'block' }), q = await c.newPage();
    await q.goto(BASE + '/apps/receta/#registro=residente'); await pausa(q, 500);
    const t = await texto(q, '#pr-registro');
    ok(nombre + ' (y no se salta ese paso)', espera.test(t) && /¿Quién eres\?/.test(t), t.slice(0, 160));
    await c.close();
  }
};

recorridos.general = async ({ p, ok, foto }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567');
  let t = await texto(p, '#pr-inicio');
  ok('Médico general: saludo, acceso a MG, guía inicial, citas de hoy y herramientas de MG', /Buen[oa]s (días|tardes|noches), Dr\. Prueba/.test(t) && /Abrir MG Assist/.test(t) && /Primeros pasos/.test(t) && /No tienes citas para hoy/.test(t) && /NEWS2/.test(t), t.slice(0, 260));
  await foto('inicio');
  await p.click('[data-pr="guia-ok"]'); await pausa(p, 150);
  ok('«Entendido» cierra «Primeros pasos» y deja la guía accesible en Más', !(await seVe(p, '#pr-guia')) && (await p.evaluate(() => localStorage.getItem('ra_v1_principal_guia'))) === '1');
  await paciente(p, 'Rosa', 'Ficticia Lara', 61, 74, 'sulfonamida');
  ok('La alergia va a la vista en la consulta', /Alergia: Sulfas/.test(await texto(p, '#pr-c-tira')), await texto(p, '#pr-c-tira'));
  await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await p.click('[data-pr="agenda"]'); await p.waitForSelector('#modal-agenda.open'); await p.click('#btn-ag-new2'); await p.waitForSelector('#modal-cita.open');
  await p.selectOption('#ct-px', await p.evaluate(() => [...document.querySelectorAll('#ct-px option')].find((o) => /Rosa/.test(o.textContent)).value));
  await p.fill('#ct-hora', '10:30'); await p.fill('#ct-motivo', 'Control de presión'); await p.click('#btn-ct-save'); await pausa(p, 500);
  if (await p.isVisible('#btn-ag-close')) await p.click('#btn-ag-close');
  await pausa(p, 200); t = await texto(p, '#pr-inicio');
  ok('La cita de hoy sale en Inicio', /10:30/.test(t) && /Rosa Ficticia Lara/.test(t), t.slice(0, 260));
  await p.click('[data-pr="agenda"]'); await p.waitForSelector('#modal-agenda.open'); await pausa(p, 200);
  await p.locator('#ag-list').getByText(/Rosa/).first().click(); await p.waitForSelector('#modal-cita-acc.open'); await p.click('#btn-ca-consulta'); await pausa(p, 600);
  ok('«Pasar a consulta» abre la consulta aquí mismo', (await capas(p)) === 'pr-consulta', await capas(p));
  await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await p.click('.pr-nav [data-tab="mas"]'); await pausa(p, 150); t = await texto(p, '#pr-mas');
  ok('«Más» tiene receta, documentos, agenda, caja y guía rápida', ['Nueva receta', 'Recetas y documentos', 'Agenda', 'Caja', 'Cómo funciona esta página'].every((x) => t.includes(x)), t); await foto('mas');
  await p.click('[data-pr="guia"]'); await pausa(p, 150); ok('La guía rápida se abre desde Más y se cierra', /Cómo funciona esta página/.test(await texto(p, '#pr-hoja'))); await p.click('[data-pr="hoja-cerrar"]'); await pausa(p, 150);
  await p.click('#pr-mas [data-tab="receta"]'); await pausa(p, 200); ok('Receta, Perfil, Estudio y Pacientes se abren', await seVe(p, '#tab-receta'));
  for (const [ir, ver] of [['.pr-ava', '#tab-perfil'], ['.pr-nav [data-tab="estudio"]', '#pr-estudio'], ['.pr-nav [data-tab="pacientes"]', '#pr-px-l .pr-fila']]) { await p.click(ir); await pausa(p, 200); ok('  · ' + ver, await seVe(p, ver)); }
  for (const a of ['caja', 'agenda', 'nota', 'hc', 'estudios', 'referencia', 'consentimiento', 'cita', 'expediente']) {
    await p.evaluate((x) => { document.querySelectorAll('.modal-backdrop.open').forEach((m) => m.classList.remove('open')); location.hash = '#accion=' + x; }, a); await pausa(p, 350);
    const c = await capas(p); if (!/modal-/.test(c)) ok('El Hub puede abrir directo: ' + a, false, c);
  }
  ok('Las acciones directas del Hub (#accion=) abren su hoja', true);
  await p.evaluate(() => { document.querySelectorAll('.modal-backdrop.open').forEach((m) => m.classList.remove('open')); location.hash = '#accion=paciente'; }); await pausa(p, 400);
  ok('«Nuevo paciente» desde el Hub despliega el formulario', await p.evaluate(() => document.getElementById('pr-px-completo').open));
};

recorridos.estudiante = async ({ p, ok, foto }) => {
  await registra(p, 'estudiante', 'pedi', 'Sofía Prueba Luna'); await p.evaluate(() => localStorage.setItem('ra_v1_receta_pdf_entrega', 'descargar'));
  const t = await texto(p, '#pr-inicio'); await foto('inicio');
  ok('Estudiante: saludo por su nombre, las 5 de hoy y 3 casos ficticios', /Hola, Sofía\./.test(t) && /Haz las 5 de hoy/.test(t) && (t.match(/Caso de práctica/g) || []).length === 3, t.slice(0, 260));
  await p.click('#pr-inicio .pr-fila >> nth=0'); await p.waitForSelector('#modal-expediente.open');
  ok('El expediente de práctica no ofrece recetar ni pedir firmas', !(await seVe(p, '#btn-exp-rx')) && !(await seVe(p, '[data-exp-firma]')) && /Practicar/.test(await texto(p, '#btn-exp-atender')));
  await p.click('#btn-exp-atender'); await p.waitForSelector('#pr-consulta.abierta'); await pausa(p, 200);
  ok('La consulta de práctica no ofrece recetar', !(await seVe(p, '[data-pr="guardar-rx"]')));
  await p.fill('#pr-nota', 'Caso: fiebre de 3 días.'); await p.fill('#pr-dx', 'Fiebre'); await p.fill('#pr-plan', 'Vigilancia.'); await p.click('[data-pr="guardar"]');
  await p.waitForSelector('#modal-expediente.open'); await pausa(p, 400);
  ok('Guarda sin cédula, marcada como práctica', /N-000001/.test(await texto(p, '#modal-expediente')) && /Práctica · /.test(await texto(p, '#modal-expediente')));
  await p.click('#btn-exp-atender'); await p.waitForSelector('#pr-consulta.abierta'); await p.fill('#pr-nota', 'Segunda nota.'); await p.click('[data-pr="completa"]'); await p.waitForSelector('#modal-nota.open'); await pausa(p, 200);
  const sinReceta = !(await seVe(p, '#btn-nota-emit-rx'));
  await p.fill('#nota-diag', 'Caso 2'); await p.fill('#nota-expl', 'Sin datos.'); await p.fill('#nota-plan', 'Revisar.');
  const [d] = await Promise.all([p.waitForEvent('download', { timeout: 15000 }), p.click('#btn-nota-emit')]);
  ok('La nota completa también, y baja su PDF', sinReceta && fs.readFileSync(await d.path(), 'latin1').includes('SIN VALIDEZ CL'));
  await pausa(p, 600); ok('Y la consulta se cierra sola', !(await seVe(p, '#pr-consulta')) && /N-000002/.test(await texto(p, '#modal-expediente')));
  await cierraExpediente(p); await pausa(p, 200); await p.click('.pr-nav [data-tab="mas"]'); await pausa(p, 150); await p.click('#pr-mas-todo summary'); await pausa(p, 150);
  const m = (await texto(p, '#pr-mas')) + (await texto(p, '#pr-mas-todo'));
  ok('«Más» del estudiante: historia clínica y respaldo, sin receta, agenda ni caja', /Exportar respaldo/.test(m) && /Historia clínica/.test(m) && !/Nueva receta|Nueva cita|Registrar cobro|Consentimiento informado/.test(m), m);
};

recorridos.candado = async ({ p, ok, foto }) => {
  await registra(p, 'residente', 'mi', 'Dr. Raúl Prueba Paz', '1234567'); await paciente(p, 'Hugo', 'Ficticio Vera', 57, 80);
  await p.fill('#pr-nota', 'Disnea de esfuerzo desde hace una semana.'); await p.fill('#pr-dx', 'Insuficiencia cardiaca');
  await p.evaluate(() => document.getElementById('btn-vault-lock-dash').click()); await pausa(p, 700); await foto('bloqueada');
  const queda = await p.evaluate(() => document.body.innerText + [...document.querySelectorAll('input, textarea')].map((x) => x.value).join(' '));
  ok('Al bloquear no queda nada del paciente en pantalla', !/Hugo|Disnea|cardiaca/.test(queda) && (await p.$$('#pr-marcos iframe')).length === 0);
  const guardado = await p.evaluate(() => localStorage.getItem('ra_v1_receta_consulta') || '');
  ok('Lo que estabas escribiendo quedó cifrado', guardado.length > 60 && !/Disnea|Hugo/.test(guardado), guardado.slice(0, 60));
  ok('Al bloquear no queda puerta para usar las apps sin entrar', !(await seVe(p, '.pr-afuera a')));
  await entra(p); await pausa(p, 500);
  ok('Con el PIN regresa a la misma consulta', (await seVe(p, '#pr-consulta')) && (await p.inputValue('#pr-nota')).startsWith('Disnea') && (await p.inputValue('#pr-dx')) === 'Insuficiencia cardiaca');
  await p.reload(); await pausa(p, 600); await entra(p); const t = await texto(p, '#pr-inicio');
  ok('Si cerraste la página, Inicio la ofrece', /Consulta sin guardar/.test(t) && /Hugo Ficticio/.test(t), t.slice(0, 200));
  await p.click('[data-pr="seguir"]'); await p.waitForSelector('#pr-consulta.abierta'); ok('Y se retoma completa', (await p.inputValue('#pr-nota')).startsWith('Disnea'));
};

recorridos.bloqueosolo = async ({ p, c, ok, foto }) => {
  // Reloj simulado y un micrófono de mentira, para no esperar 5 minutos de verdad
  await c.addInitScript(() => { try { Object.defineProperty(navigator, 'mediaDevices', { configurable: true, value: { getUserMedia: async () => { const pista = { readyState: 'live', stop() { pista.readyState = 'ended'; } }; return { getTracks: () => [pista] }; } } }); } catch (_) {} });
  await c.clock.install(); const minutos = async (n) => { for (let i = 0; i < n * 2; i++) await c.clock.runFor(30000); }, sesion = () => p.evaluate(() => document.body.classList.contains('pr-abierta'));
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Nora', 'Ficticia Gil', 66, 58); await p.fill('#pr-nota', 'Consulta larga.'); await herramienta(p, 'mg', 1);
  const mg = dentro(p, 'mg'), campo = '#calc-renal input[type="number"]'; await mg.evaluate((x) => { const e = document.querySelector(x); e.value = '1.4'; e.dispatchEvent(new Event('input', { bubbles: true })); return navigator.mediaDevices.getUserMedia({ audio: true }).then((m) => { window.__mic = m; }); }, campo);
  await minutos(5.5); ok('Mientras se graba una consulta no se bloquea', await sesion());
  await mg.evaluate(() => window.__mic.getTracks().forEach((t) => t.stop())); await minutos(5.5); await foto('bloqueada');
  ok('Al terminar, 5 min sin uso la bloquean y no se ve la app', !(await sesion()) && (await seVe(p, '#vault-unlock-card')) && !(await seVe(p, '#pr-panel .pr-tira')));
  await entra(p); await pausa(p, 600);
  ok('Con el PIN regresa a la app tal como estaba', (await capas(p)) === 'pr-consulta,pr-panel' && (await dentro(p, 'mg').evaluate((x) => document.querySelector(x).value, campo)) === '1.4', await capas(p));
  await p.click('[data-pr="p-atras"]'); await pausa(p, 200); ok('Y la nota sigue ahí', (await p.inputValue('#pr-nota')) === 'Consulta larga.'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await p.click('.pr-nav [data-tab="estudio"]'); await p.click('#pr-estudio [data-k="las5"]'); await abierta(p, 'diagnostico'); await minutos(5.5);
  ok('Una clase o Las 5 siguen a la vista aunque la sesión se cierre', !(await sesion()) && (await capas(p)) === 'pr-panel', await capas(p)); await p.click('[data-pr="p-atras"]'); await pausa(p, 300); ok('Y al salir pide el PIN', (await capas(p)) === '' && (await seVe(p, '#vault-unlock-card')));
};

recorridos.teclado = async ({ p, ok }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Nora', 'Ficticia Gil', 66, 58);
  /* El teclado encoge la página: en unos instantes el campo con el cursor vuelve a quedar a la vista */
  const alaVista = (f, id) => f.waitForFunction((x) => { const e = document.activeElement, r = e.getBoundingClientRect(); return e.id === x && innerHeight < 440 && r.top < innerHeight - 60 && r.bottom > 60 && (r.height > innerHeight - 80 || r.bottom <= innerHeight); }, id, { timeout: 5000 }).then(() => true, () => false);
  await p.focus('#pr-plan'); await p.setViewportSize({ width: 390, height: 430 }); ok('Con el teclado abierto, el campo de la consulta sigue a la vista', await alaVista(p, 'pr-plan')); await p.setViewportSize({ width: 390, height: 844 });
  await p.click('#pr-consulta [data-pr="herr"][data-i="5"]'); await abierta(p, '/mg/'); await pausa(p, 700); const f = dentro(p, 'mg'); await f.evaluate(() => { const n = document.getElementById('nota-input'); n.scrollIntoView({ block: 'end' }); n.focus({ preventScroll: true }); });
  await p.setViewportSize({ width: 390, height: 430 }); ok('Y el de una app abierta adentro, también', await alaVista(f, 'nota-input'));
};

recorridos.atras = async ({ p, ok }) => {
  await p.goto(BASE + '/404.html'); await registra(p, 'residente', 'uci', 'Dra. Ana Prueba', '1234567'); await paciente(p, 'Leo', 'Ficticio Mora', 40, 70);
  await herramienta(p, 'uci', 0); const vuelve = async () => { await p.goBack().catch(() => {}); await pausa(p, 350); return capas(p); }, enSesion = () => p.evaluate(() => document.body.classList.contains('pr-abierta'));
  ok('El botón «atrás» del teléfono cierra de una en una: app, consulta', (await capas(p)) === 'pr-consulta,pr-panel' && (await vuelve()) === 'pr-consulta' && (await vuelve()) === '' && (await enSesion()));
  await p.click('[data-pr="cambiar"]'); await pausa(p, 200); ok('… la hoja de especialidades', (await capas(p)) === 'pr-velo' && (await vuelve()) === '' && (await enSesion()));
  await p.click('#pr-inicio .pr-fila >> nth=0'); await pausa(p, 300); ok('… y el expediente', (await capas(p)) === 'modal-expediente' && (await vuelve()) === '' && (await enSesion()));
  await p.click('.pr-nav [data-pr="app"]'); await abierta(p, '/uci/'); await pausa(p, 300); await p.click('[data-pr="p-atras"]'); await pausa(p, 400);
  ok('Volver con el botón de la página no deja pasos de más', await p.evaluate(() => !(history.state && history.state.pr)));
};

recorridos.yaexistia = async ({ p, ok, foto }) => {
  await p.goto(BASE + '/apps/receta/'); await p.evaluate(() => { localStorage.setItem('ra_v1_principal', '0'); localStorage.setItem('ra_v1_med_nombre', 'Dr. Viejo Prueba'); localStorage.setItem('ra_v1_med_cedula', '1234567'); });
  await p.reload(); await pausa(p, 400); ok('La vista clásica sigue igual', (await seVe(p, '#vault-create-card')) && !(await seVe(p, '#pr-registro')) && /Recetario/.test(await p.title()));
  await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN); await p.click('#btn-vault-create'); await codigo(p);
  await p.evaluate(() => localStorage.removeItem('ra_v1_principal')); await p.reload(); await pausa(p, 500); await entra(p); await pausa(p, 900); await foto('invitacion');
  ok('A quien ya tenía cuenta se le ofrece una vez', /Estrena tu página principal/.test(await texto(p, '#pr-hoja')));
  await p.click('[data-pr="ahora-no"]'); await pausa(p, 200); ok('«Ahora no» la deja como estaba', (await seVe(p, '#vault-open-dash')) && (await p.evaluate(() => localStorage.getItem('ra_v1_principal'))) === '0');
  await p.click('.nav-bar:not(.pr-nav) [data-tab="perfil"]'); await pausa(p, 200); await p.click('#pr-activar button'); await pausa(p, 400); await p.click('#pr-hoja [data-r="general"]'); await pausa(p, 500); await p.click('[data-pr="elegir-esp"][data-e="cx"]'); await pausa(p, 700);
  ok('Se enciende después desde Perfil', /En Cx Assist/.test(await texto(p, '#pr-inicio')));
  await p.click('.pr-nav [data-tab="mas"]'); await p.click('[data-pr="quien-soy"]'); await pausa(p, 200);
  await Promise.all([p.waitForNavigation({ waitUntil: 'load', timeout: 10000 }).catch(() => {}), p.click('[data-pr="clasica"]')]); await pausa(p, 600);
  ok('Y se puede volver a la vista clásica', (await p.evaluate(() => localStorage.getItem('ra_v1_principal'))) === '0' && (await seVe(p, '#vault-unlock-card')));
};

recorridos.buscar = async ({ p, ok }) => {
  await registra(p, 'general', 'mg', 'Dra. Eva Prueba', '1234567'); await paciente(p, 'Carmen', 'Ficticia Peña', 48, 66); await p.click('[data-pr="c-atras"]'); await pausa(p, 150);
  const busca = async (t) => { await p.click('[data-pr="buscar"]'); await pausa(p, 150); await p.fill('#pr-b-q', t); await pausa(p, 150); return texto(p, '#pr-b-r'); };
  ok('Busca pacientes sin importar acentos', /Carmen Ficticia/.test(await busca('pena'))); await p.keyboard.press('Escape'); await pausa(p, 150);
  ok('Busca escalas de otras especialidades', /Alvarado/.test(await busca('alvarado'))); await p.click('[data-pr="b-herr"]'); await abierta(p, '/cx/'); await pausa(p, 700);
  ok('Y las abre en su app', await dentro(p, 'cx').evaluate(() => !!document.getElementById('calc-alvarado').offsetParent)); await p.click('[data-pr="p-atras"]'); await pausa(p, 200);
  await busca('metformina'); await p.click('[data-pr="b-med"]'); await pausa(p, 400); ok('Un medicamento lleva a la receta', (await seVe(p, '#tab-receta')) && /metform/i.test(await p.inputValue('#rx-cat-q')));
  await p.click('.pr-nav [data-tab="inicio"]'); await busca('neumonia'); await p.click('[data-pr="b-app"]'); await abierta(p, '/mg/'); await pausa(p, 500);
  ok('Lo demás se busca dentro de la app', (await dentro(p, 'mg').evaluate(() => document.getElementById('quick-jump-input').value)) === 'neumonia');
};

recorridos.nota = async ({ p, ok, foto }) => {
  await registra(p, 'residente', 'pedi', 'Dra. Sofía Márquez Ruiz', '7654321'); await p.click('[data-pr="nueva"]'); await pausa(p, 200);
  await p.fill('#pr-q-nom', 'Mateo'); await p.fill('#pr-q-ape', 'Ficticio León'); await p.fill('#pr-q-fnac', '2022-10-03'); await p.fill('#pr-q-peso', '16.5'); await p.click('[data-pr="q-al"][data-al="betalactamico_penicilina"]'); await p.click('#pr-q-form button[type="submit"]'); await p.waitForSelector('#pr-consulta.abierta');
  await p.fill('#pr-nota', 'Tos y fiebre de 2 días.'); await herramienta(p, 'pedi', 0); await foto('pedi');
  const f = await dentro(p, 'pedi').evaluate(() => localStorage.getItem('ra_v1_pedi_fichas') || Object.keys(localStorage).filter((k) => /pedi_fichas/.test(k)).map((k) => localStorage.getItem(k)).join(''));
  ok('La app abre con el paciente, su peso y su alergia', /Mateo/.test(f) && /16\.5/.test(f) && /enicilin/.test(f), f.slice(0, 200));
  await dentro(p, 'pedi').evaluate(() => document.getElementById('btn-dos-note').click()); await pausa(p, 300); await p.click('[data-pr="p-atras"]'); await pausa(p, 400);
  let n = await p.inputValue('#pr-nota'); ok('«Copiar a nota» llega a la nota de la consulta', n.startsWith('Tos y fiebre') && n.length > 60, n);
  await p.click('#pr-consulta .pr-esp'); await pausa(p, 300); await p.click('[data-pr="elegir-esp"][data-e="orl"]'); await pausa(p, 300);
  ok('Cambiar de especialidad conserva paciente y nota', (await p.inputValue('#pr-nota')) === n && /Mateo/.test(await texto(p, '#pr-c-tira')) && /ORL Assist/.test(await texto(p, '#pr-c-esp')));
  await herramienta(p, 'orl', 1); ok('Y la otra app abre con el mismo paciente', /Mateo/.test(await dentro(p, 'orl').evaluate(() => JSON.stringify(localStorage)))); await p.click('[data-pr="p-atras"]'); await pausa(p, 200);
  await p.click('[data-pr="guardar"]'); ok('Sin diagnóstico no guarda y lo dice', /Falta el diagnóstico/.test(await texto(p, '#pr-c-error')));
  await p.fill('#pr-dx', 'Rinofaringitis aguda'); await p.fill('#pr-plan', 'Datos de alarma y revisión en 48 h.'); await p.click('[data-pr="guardar"]'); await p.waitForSelector('#modal-expediente.open'); await pausa(p, 400);
  ok('La nota queda en el Expediente', /N-000001/.test(await texto(p, '#modal-expediente'))); await foto('expediente');
  await cierraExpediente(p); await pausa(p, 200); await p.click('#pr-inicio .pr-fila >> nth=0'); await p.waitForSelector('#modal-expediente.open'); await p.click('#btn-exp-atender'); await p.waitForSelector('#pr-consulta.abierta');
  await p.fill('#pr-nota', 'Control.'); await p.fill('#pr-dx', 'Rinofaringitis en remisión'); await p.click('[data-pr="guardar-rx"]'); await p.waitForFunction(() => document.getElementById('rx-diag').value !== '', null, { timeout: 15000 }).catch(() => {});
  n = await p.inputValue('#rx-diag'); ok('«Guardar y recetar» abre la receta con su diagnóstico', (await seVe(p, '#tab-receta')) && n === 'Rinofaringitis en remisión', n);
};

recorridos.regresos = async ({ p, ok, foto }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Irma', 'Ficticia Sosa', 52, 71); await p.fill('#pr-nota', 'Viene a control.'); await herramienta(p, 'mg', 5);
  await dentro(p, 'mg').evaluate(() => { const n = document.getElementById('nota-input'); n.value = 'Cefalea ocasional. TA 142/88.'; n.dispatchEvent(new Event('input', { bubbles: true })); });
  await envia(p, 'mg', 'btn-consulta-expediente');
  let n = await p.inputValue('#pr-nota'); ok('«Guardar consulta completa» de MG regresa a la consulta, sin perder lo escrito', /Viene a control/.test(n) && /Cefalea ocasional/.test(n) && (await capas(p)) === 'pr-consulta', n + ' ' + (await capas(p)));
  await p.fill('#pr-dx', 'Hipertensión arterial'); await p.fill('#pr-plan', 'Control en un mes.'); await p.click('[data-pr="guardar"]'); await pausa(p, 1300); ok('Se guarda y sigue en el paciente', /modal-(expediente|importar|hc-import)/.test(await capas(p)), await capas(p)); await foto('mg');
  await p.evaluate(() => document.querySelectorAll('.modal-backdrop.open').forEach((m) => m.classList.remove('open'))); await pausa(p, 300);
  await p.click('.pr-nav [data-pr="app"]'); await abierta(p, '/mg/'); await pausa(p, 500);
  await dentro(p, 'mg').evaluate(() => document.querySelector('.quick-chip[data-qact="rx-ivu"]').click()); await pausa(p, 300); await envia(p, 'mg', 'btn-receta-recetario');
  ok('«Emitir en Recetario» de MG llega a revisar la receta, sin salir de la página', /modal-importar/.test(await capas(p)) && (await p.evaluate(() => document.body.classList.contains('pr-abierta'))), await capas(p));
};

recorridos.mismopaciente = async ({ p, ok, foto }) => {
  // Lo más delicado: que la app nunca calcule con los datos de otro paciente
  await registra(p, 'general', 'pedi', 'Dr. Luis Prueba Soto', '1234567'); const iniciales = () => dentro(p, 'pedi').evaluate(() => document.querySelector('#px-chip-label').textContent.trim()), tira = () => texto(p, '#pr-p-tira');
  const nuevo = async (n, a, peso) => { await p.click('[data-pr="nueva"]'); await pausa(p, 200); if (await p.isVisible('[data-pr="q-nuevo"]')) await p.click('[data-pr="q-nuevo"]'); await p.fill('#pr-q-nom', n); await p.fill('#pr-q-ape', a); await p.fill('#pr-q-fnac', '2020-05-01'); await p.fill('#pr-q-peso', String(peso)); await p.click('#pr-q-form button[type="submit"]'); await p.waitForSelector('#pr-consulta.abierta'); };
  await nuevo('Mateo', 'Ficticio León', 16); await herramienta(p, 'pedi', 0); ok('Pedi abre con el paciente de la consulta', /^MFL/.test(await iniciales()) && /16/.test(await iniciales()), await iniciales()); await p.click('[data-pr="p-atras"]'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await nuevo('Zoe', 'Inventada Cruz', 9); await p.click('#pr-consulta [data-pr="herr"][data-i="0"]'); await abierta(p, '/pedi/'); ok('Con otro paciente, no se deja usar hasta que cambió', /^ZIC/.test(await iniciales()) && /9/.test(await iniciales()), await iniciales()); await p.click('[data-pr="p-atras"]');
  await p.click('.pr-cuerpo [data-pr="app"]'); await abierta(p, '/pedi/'); await dentro(p, 'pedi').evaluate(() => { document.querySelector('#px-chip-label').textContent = 'MFL · 16k'; document.getElementById('nota-input').value = 'Nota de otro paciente.'; }); await p.click('[data-pr="p-atras"]'); await pausa(p, 200);
  ok('Una nota escrita adentro para otro paciente no entra a esta consulta', !/otro paciente/.test(await p.inputValue('#pr-nota')), await p.inputValue('#pr-nota')); await p.click('.pr-cuerpo [data-pr="app"]'); await abierta(p, '/pedi/'); await pausa(p, 200); ok('Si adentro quedó otro paciente, al volver a abrirla pone el de la consulta', /^ZIC/.test(await iniciales()), await iniciales()); await p.click('[data-pr="p-atras"]'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await dentro(p, 'pedi').evaluate(() => { const lee = Storage.prototype.getItem; Storage.prototype.getItem = function (k) { return k === 'ra_v1_receta_atender' ? null : lee.call(this, k); }; }); await nuevo('Leo', 'Supuesto Mora', 30); await p.click('.pr-cuerpo [data-pr="app"]'); await p.waitForFunction(() => /no tiene a este paciente/.test(document.getElementById('pr-p-tira').innerText), null, { timeout: 9000 }).catch(() => {}); await foto('aviso');
  ok('Si la app no lo recibió, lo dice en rojo en vez de fingir', /no tiene a este paciente/.test(await tira()) && /^ZIC/.test(await iniciales()), await tira());
};

/* ---------- Seguridad del paciente: lo que la revisión de la v1.68 encontró ---------- */
/* Adentro de la app el médico captura a otro paciente (ficha sin número de expediente) y la deja activa */
const otroAdentro = async (p, app, nombre) => {
  await dentro(p, app).evaluate(([a, n]) => { const k = 'ra_v1_' + a + '_fichas', L = JSON.parse(localStorage.getItem(k)), o = Object.assign({}, L[0], { id: 'px_otro', nombre: n, peso: 90 }); delete o.rxPacienteId; localStorage.setItem(k, JSON.stringify([o].concat(L))); localStorage.setItem('ra_v1_' + a + '_active_ficha', 'px_otro'); location.reload(); }, [app, nombre]);
  await pausa(p, 300); await abierta(p, '/' + app + '/'); await pausa(p, 500);
};
recorridos.otranota = async ({ p, ok, foto }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Ana', 'Ficticia Ruiz', 40, 60); await p.fill('#pr-nota', 'Nota de Ana.'); await herramienta(p, 'mg', 5);
  await otroAdentro(p, 'mg', 'Beto Supuesto Cruz'); await dentro(p, 'mg').evaluate(() => { const n = document.getElementById('nota-input'); n.value = 'Lumbalgia de Beto.'; n.dispatchEvent(new Event('input', { bubbles: true })); });
  await envia(p, 'mg', 'btn-consulta-expediente'); await foto('otro');
  ok('La nota de otro paciente no entra a la consulta: se abre para que elijas de quién es', (await capas(p)) === 'modal-nota-import' && /Beto/.test(await texto(p, '#modal-nota-import')), await capas(p));
  await p.evaluate(() => document.getElementById('modal-nota-import').classList.remove('open')); await pausa(p, 300);
  ok('Y queda a la vista en Inicio hasta que la recibas', /Llegó algo de tu especialidad/.test(await texto(p, '#pr-inicio')) && /Consulta sin guardar/.test(await texto(p, '#pr-inicio')), (await texto(p, '#pr-inicio')).slice(0, 300));
  await p.click('[data-pr="recibir"]'); await pausa(p, 200); ok('«Abrir» la recibe', (await capas(p)) === 'modal-nota-import'); await p.evaluate(() => document.getElementById('modal-nota-import').classList.remove('open'));
  await p.click('[data-pr="seguir"]'); await pausa(p, 300); ok('La nota de Ana sigue igual', (await p.inputValue('#pr-nota')) === 'Nota de Ana.', await p.inputValue('#pr-nota'));
  await p.evaluate(() => window.RAPrincipal.notaEmitida(document.querySelector('#pr-inicio [data-pr="seguir"], #pr-inicio .pr-fila[data-id]')?.dataset.id || '', false)); await p.click('[data-pr="c-atras"]'); await pausa(p, 300);
  ok('Emitir otra nota de Ana no borra la que está escribiendo', /Consulta sin guardar/.test(await texto(p, '#pr-inicio')));
};
recorridos.datosdistintos = async ({ p, ok, foto }) => {
  await registra(p, 'general', 'pedi', 'Dr. Luis Prueba Soto', '1234567'); const tira = () => texto(p, '#pr-p-tira');
  await p.click('[data-pr="nueva"]'); await pausa(p, 200); await p.fill('#pr-q-nom', 'Mateo'); await p.fill('#pr-q-ape', 'Ficticio León'); await p.fill('#pr-q-fnac', '2022-10-03'); await p.fill('#pr-q-peso', '61'); await p.click('#pr-q-form button[type="submit"]'); await p.waitForSelector('#pr-consulta.abierta');
  await herramienta(p, 'pedi', 0); ok('Con los mismos datos no avisa nada', !/Corrige adentro/.test(await tira()), await tira()); await p.click('[data-pr="p-atras"]'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await p.click('#pr-inicio .pr-fila >> nth=0'); await p.waitForSelector('#modal-expediente.open'); await p.click('#pr-exp-editar'); await pausa(p, 400); await p.fill('#px-peso', '16'); await p.click('#btn-px-save'); await pausa(p, 700);
  await p.click('.pr-nav [data-tab="inicio"]'); await pausa(p, 200); await p.click('#pr-inicio .pr-fila >> nth=0'); await p.waitForSelector('#modal-expediente.open'); await p.click('#btn-exp-atender'); await p.waitForSelector('#pr-consulta.abierta'); await herramienta(p, 'pedi', 0); await foto('peso');
  ok('Si corriges el peso en el expediente, la tira avisa que adentro sigue el anterior', /Corrige adentro: peso 61 kg \(aquí 16 kg\)/.test(await tira()), await tira());
  await p.click('[data-pr="p-atras"]'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200); await p.click('[data-pr="nueva"]'); await pausa(p, 200); await p.click('[data-pr="q-nuevo"]'); await p.fill('#pr-q-nom', 'Mateo'); await p.fill('#pr-q-ape', 'ficticio leon'); await p.fill('#pr-q-peso', '9'); await p.click('#pr-q-form button[type="submit"]'); await p.waitForSelector('#modal-confirm.open'); await p.click('#btn-confirm-cancel'); await pausa(p, 300);
  ok('No se registran dos pacientes con el nombre idéntico', /Ese nombre ya existe/.test(await texto(p, '#pr-q-error')) && (await p.evaluate(() => document.querySelectorAll('#pr-inicio .pr-fila[data-id]').length)) === 1, await texto(p, '#pr-q-error'));
  await p.fill('#pr-q-ape', 'Ficticio León Mora'); await p.click('#pr-q-form button[type="submit"]'); await p.waitForSelector('#pr-consulta.abierta'); ok('Con su segundo apellido sí, y es otro', /León Mora/.test(await texto(p, '#pr-c-tira')) && /9 kg/.test(await texto(p, '#pr-c-tira')), await texto(p, '#pr-c-tira'));
};
recorridos.grabando = async ({ p, c, ok }) => {
  await c.addInitScript(() => { const graba = async () => ({ getTracks: () => [{ readyState: 'live', stop() {} }], getAudioTracks: () => [] }); if (window.MediaDevices) MediaDevices.prototype.getUserMedia = graba; else if (!navigator.mediaDevices) Object.defineProperty(navigator, 'mediaDevices', { value: { getUserMedia: graba }, configurable: true }); });
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Ana', 'Ficticia Ruiz', 40, 60); await herramienta(p, 'mg', 1); await dentro(p, 'mg').evaluate(() => navigator.mediaDevices.getUserMedia({ audio: true })); const activo = () => p.evaluate(() => { const L = JSON.parse(localStorage.getItem('ra_v1_mg_fichas')), x = L.find((f) => f.id === localStorage.getItem('ra_v1_mg_active_ficha').replace(/"/g, '')); return x.nombre; });
  await p.click('[data-pr="p-atras"]'); await p.click('[data-pr="c-atras"]'); await pausa(p, 200); await paciente(p, 'Beto', 'Supuesto Cruz', 50, 90); await pausa(p, 900);
  ok('Abrir la consulta de otro paciente no toca la grabación en curso', /Ana/.test(await activo()), await activo());
  await p.click('#pr-consulta [data-pr="herr"][data-i="1"]'); await p.waitForSelector('#modal-confirm.open'); ok('Al abrir la app pregunta antes de borrarla', /grabando la consulta de Ana Ficticia Ruiz/.test(await texto(p, '#modal-confirm')), await texto(p, '#modal-confirm'));
  await p.click('#btn-confirm-cancel'); await pausa(p, 300); ok('Si cancelas, todo sigue como estaba', /Ana/.test(await activo()) && (await capas(p)) === 'pr-consulta', await capas(p));
  await p.click('#pr-consulta [data-pr="herr"][data-i="1"]'); await p.waitForSelector('#modal-confirm.open'); await p.click('#btn-confirm-ok'); await abierta(p, '/mg/'); await pausa(p, 500); ok('Si confirmas, abre con el paciente nuevo', /Beto/.test(await activo()), await activo());
};
recorridos.otrareceta = async ({ p, ok }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Ana', 'Ficticia Ruiz', 40, 60); await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  await p.click('.pr-nav [data-tab="mas"]'); await p.click('#pr-mas [data-tab="receta"]'); await p.fill('#rx-cat-q', 'paracetamol'); await pausa(p, 500); await p.locator('#rx-cat-results button').first().click(); await pausa(p, 400); if (await p.isVisible('#btn-tpl-use')) await p.click('#btn-tpl-use'); else { if (!(await p.inputValue('#rx-ed-dosis'))) await p.fill('#rx-ed-dosis', '500 mg'); await p.click('#btn-rx-ed-add'); } await pausa(p, 400); const n = () => p.evaluate(() => Number(document.getElementById('rx-items-count').textContent)); const antes = await n();
  await p.click('.pr-nav [data-tab="inicio"]'); await paciente(p, 'Beto', 'Supuesto Cruz', 50, 90); await p.fill('#pr-nota', 'Dolor lumbar.'); await p.fill('#pr-dx', 'Lumbalgia'); await p.fill('#pr-plan', 'Calor local.'); await p.click('[data-pr="guardar-rx"]'); await p.waitForSelector('#modal-confirm.open');
  ok('«Guardar y recetar» avisa que quedó otra receta sin emitir', antes >= 1 && /Hay una receta sin emitir/.test(await texto(p, '#modal-confirm')), antes); await p.click('#btn-confirm-ok'); await p.waitForFunction(() => document.getElementById('rx-diag').value === 'Lumbalgia', null, { timeout: 15000 });
  ok('Y si confirmas, la de Beto empieza en blanco', (await n()) === 0, await n());
};

/* ---------- Alguien que entra por primera vez ---------- */
recorridos.nuevo = async ({ p, ok, foto }) => {
  await registra(p, 'residente', 'tyo', 'Dra. Eva Prueba Gil'); let t = await texto(p, '#pr-inicio'); await foto('inicio');
  ok('Cada herramienta dice para qué sirve', /Caprini\s*Riesgo de trombosis/.test(t) && /Clasificación de fracturas\s*Atlas con láminas/.test(t), t.slice(-420)); ok('Sin palabras internas: «Agrega tus guardias»', /Agrega tus guardias/.test(t) && !/rol de guardias en Ritmo/.test(t));
  const busca = async (x) => { await p.click('[data-pr="buscar"]'); await pausa(p, 150); await p.fill('#pr-b-q', x); await pausa(p, 150); const r = await texto(p, '#pr-b-r'); await p.keyboard.press('Escape'); await pausa(p, 150); return r; };
  ok('Se busca por el problema: «trombosis» encuentra Caprini', /Caprini/.test(await busca('trombosis'))); ok('«apendicitis» encuentra Alvarado, de Cirugía', /Alvarado[\s\S]*Cx Assist/.test(await busca('apendicitis')));
  await p.click('[data-pr="probar"]'); await p.waitForSelector('#pr-consulta.abierta'); ok('«Probar con un paciente ficticio» abre una consulta marcada', /Elena Caso de práctica/.test(await texto(p, '#pr-c-tira')) && /caso de práctica/i.test(await texto(p, '#pr-consulta')), await texto(p, '#pr-c-tira')); await foto('probar');
  await herramienta(p, 'tyo', 2); ok('El (+) de TyO no sale con un paciente del Expediente: ya está registrado aquí', await dentro(p, 'tyo').evaluate(() => getComputedStyle(document.getElementById('btn-fab-ingreso')).display === 'none')); ok('Y la app abre con sus datos', /Elena/.test(await texto(p, '#pr-p-tira')) && !/Corrige adentro/.test(await texto(p, '#pr-p-tira')), await texto(p, '#pr-p-tira')); await p.click('[data-pr="p-atras"]'); await pausa(p, 150);
  await p.fill('#pr-nota', 'Dolor de cadera.'); await p.fill('#pr-dx', 'Coxalgia'); await p.fill('#pr-plan', 'Radiografía.'); await p.click('[data-pr="guardar"]'); await p.waitForSelector('#modal-expediente.open', { timeout: 20000 }); ok('Guarda sin pedir cédula, porque es ficticio', /Coxalgia/.test(await texto(p, '#modal-expediente'))); await cierraExpediente(p); await pausa(p, 300);
  ok('Los primeros pasos siguen ahí hasta registrar a un paciente real', /Primeros pasos/.test(await texto(p, '#pr-inicio')));
};

recorridos.psiquiatria = async ({ p, ok }) => {
  await registra(p, 'residente', 'psiq', 'Dra. Eva Prueba Gil', '1234567'); await paciente(p, 'Irma', 'Ficticia Sosa', 52, 71); await herramienta(p, 'psiq', 3); await p.click('[data-pr="p-atras"]'); await pausa(p, 150); await herramienta(p, 'psiq', 0);
  const f = dentro(p, 'psiq'), r = await f.evaluate(() => { const c = document.getElementById('panel-phq9').getBoundingClientRect(); return { y: c.top, alto: c.height, guarda: Object.keys(localStorage).filter((k) => /psiq/.test(k)).map((k) => localStorage.getItem(k)).join('') }; });
  ok('PHQ-9 a la vista, aunque antes se abriera CIWA-Ar', r.alto > 50 && r.y > 0 && r.y < 140, r.y); ok('A Psiq solo le llegan iniciales', /I\.F\.S/.test(r.guarda) && !/Irma|Ficticia|Sosa/.test(r.guarda));
  await f.evaluate(() => { const n = document.getElementById('nota-raw'); n.value = 'Insomnio de conciliación.'; n.dispatchEvent(new Event('input', { bubbles: true })); }); await envia(p, 'psiq', 'btn-consulta-expediente');
  ok('Y su nota regresa al mismo paciente', /Insomnio de conciliación/.test(await p.inputValue('#pr-nota')) && /Irma Ficticia/.test(await texto(p, '#pr-c-tira')));
};

recorridos.estudio = async ({ p, ok, foto }) => {
  await registra(p, 'residente', 'cx', 'Dr. Luis Prueba Soto', '1234567'); await p.click('.pr-nav [data-tab="estudio"]');
  for (const [k, donde, ruta, dice] of [['las5', '#pr-estudio', /^\/diagnostico\//, /Pregunta 1 de 5/], ['enarm', '#pr-estudio', /^\/apps\/enarm\//, /ENARM/], ['study', '#pr-estudio', /^\/apps\/study\//, /Cirugía General/], ['ritmo', '#pr-estudio', /^\/apps\/ritmo\//, /Ritmo/], ['apps', '#pr-mas', /^\/\?apps/, /Traumatología/]]) {
    if (k === 'apps') await p.click('.pr-nav [data-tab="mas"]');
    await p.click(`${donde} [data-k="${k}"]`); await abierta(p, '/'); await p.waitForFunction((re) => new RegExp(re).test(document.querySelector('#pr-marcos iframe.visible').contentWindow.document.body.innerText), dice.source, { timeout: 15000 }).catch(() => {}); await pausa(p, 300); await foto(k);
    const r = await p.evaluate(() => { const w = document.querySelector('#pr-marcos iframe.visible').contentWindow; return [w.location.pathname + w.location.search, w.document.body.innerText]; });
    ok('Se abre aquí mismo: ' + k, ruta.test(r[0]) && dice.test(r[1]), r[0] + ' ' + r[1].slice(0, 120)); if (k !== 'apps') await p.click('[data-pr="p-atras"]'); await pausa(p, 200);
  }
  const hub = p.frames().find((f) => /\?apps/.test(f.url())); ok('El catálogo no repite el encabezado', await hub.evaluate(() => getComputedStyle(document.querySelector('.app-header')).display === 'none'));
  await hub.evaluate(() => { location.href = './apps/receta/#accion=caja'; }); await pausa(p, 1500); ok('Y lo que abre el Recetario regresa a tu página', (await capas(p)) === 'modal-caja', await capas(p));
};

recorridos.muesca = async ({ p, c, ok, foto }) => {
  // iPhone con muesca (47 px arriba, 34 abajo): el margen no se suma dos veces, en la tira y en la app de adentro
  const cdp = await c.newCDPSession(p); await cdp.send('Emulation.setSafeAreaInsetsOverride', { insets: { top: 47, topMax: 47, bottom: 34, bottomMax: 34 } });
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Rosa', 'Ficticia Lara', 61, 74); await herramienta(p, 'mg', 0); await foto('mg');
  const r = await p.evaluate(() => { const f = document.querySelector('#pr-marcos iframe.visible'), d = f.contentDocument, y = f.getBoundingClientRect(), b = d.querySelector('.bottom-nav').getBoundingClientRect(); return { tira: document.getElementById('pr-p-tira').getBoundingClientRect(), titulo: y.top + d.querySelector('header h1').getBoundingClientRect().top, menu: y.top + b.bottom, alto: innerHeight }; });
  ok('Con muesca: la tira la respeta y la app empieza justo debajo', r.tira.height > 90 && r.titulo >= r.tira.bottom && r.titulo < r.tira.bottom + 40, r); ok('Y el menú de la app no queda bajo la barra del iPhone', r.menu <= r.alto - 34 + 2, r);
};

recorridos.falla = async ({ p, c, ok }) => {
  let corta = true; await p.route('**/apps/orl/**', (r) => (corta ? r.abort() : r.continue())); await registra(p, 'general', 'orl', 'Dr. Luis Prueba Soto', '1234567');
  if (WK) await c.setOffline(true);
  await p.click('.pr-nav [data-pr="app"]'); await pausa(p, 1500); ok('Si una app no abre, lo dice y deja reintentar', /no pudo abrir/.test(await texto(p, '#pr-marcos')), await texto(p, '#pr-marcos'));
  corta = false; if (WK) await c.setOffline(false); await pausa(p, 200); if (await seVe(p, '[data-pr="reintentar"]')) await p.click('[data-pr="reintentar"]');
  if (!WK) { await abierta(p, '/orl/'); ok('«Intentar otra vez» la abre', true); }
};

recorridos.sininternet = async ({ p, c, ok }) => {
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567'); await p.click('.pr-nav [data-pr="app"]'); await abierta(p, '/mg/');
  for (let i = 0; i < 60; i++) { const n = await p.evaluate(async () => { const o = []; for (const k of await caches.keys()) if (/^(receta|mg)-/.test(k)) o.push((await (await caches.open(k)).keys()).length); return o; }); if (n.length > 1 && n.every((x) => x > 6)) break; await pausa(p, 400); }
  await pausa(p, 1500); await c.setOffline(true); await p.reload(); await pausa(p, 700); await entra(p); ok('Sin internet abre y entra con el PIN', await seVe(p, '#pr-inicio'));
  await p.click('.pr-nav [data-pr="app"]'); ok('Sin internet abre la app de tu especialidad', await abierta(p, '/mg/').then(() => true, () => false)); await p.click('[data-pr="p-atras"]');
  await p.click('[data-pr="cambiar"]'); await pausa(p, 150); await p.click('[data-pr="elegir-esp"][data-e="uci"]'); await pausa(p, 200); const t0 = Date.now(); await p.click('.pr-nav [data-pr="app"]'); await p.waitForSelector('[data-pr="reintentar"]', { timeout: 9000 });
  ok('La que nunca abriste lo dice enseguida', Date.now() - t0 < 3000, Date.now() - t0); await c.setOffline(false); ok('Y se abre sola al volver la señal', await abierta(p, '/uci/').then(() => true, () => false));
};

recorridos.respaldo = async ({ p, ok }) => {
  await registra(p, 'general', 'mi', 'Dr. Luis Prueba Soto', '1234567'); await paciente(p, 'Olga', 'Ficticia Paz', 50, 60); await p.click('[data-pr="c-atras"]'); await pausa(p, 150); await p.click('.pr-nav [data-tab="mas"]'); await p.click('#pr-mas-todo summary');
  await p.fill('#bk-pass', 'respaldo-ficticio-1'); await p.fill('#bk-pass2', 'respaldo-ficticio-1'); const [d] = await Promise.all([p.waitForEvent('download'), p.click('#btn-bk-crear')]), f = path.join(os.tmpdir(), 'ra-respaldo-' + process.pid + '.json'); await d.saveAs(f);
  try {
    await p.evaluate(() => localStorage.clear()); await p.goto(BASE + '/apps/receta/?nuevo=1'); await pausa(p, 500); await p.click('[data-pr="respaldo"]'); await pausa(p, 200);
    const prueba = async (archivo, clave, ms) => { if (archivo) await p.setInputFiles('#pr-resp-f', archivo); if (clave) await p.fill('#pr-resp-c', clave); await p.click('#pr-resp button[type=submit]'); await pausa(p, ms); return texto(p, '#pr-resp-e'); };
    ok('Teléfono nuevo: explica si falta el archivo o no es un respaldo', /Elige tu archivo/.test(await prueba(null, null, 200)) && /no es un respaldo/.test(await prueba({ name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('hola') }, 'respaldo-ficticio-1', 400)));
    await prueba(f, 'otra-contrasena', 100); ok('Con otra contraseña no toca nada', (await p.waitForFunction(() => /contraseña/i.test((document.getElementById('pr-resp-e') || {}).textContent || ''), null, { timeout: 40000 }).then(() => true, () => false)) && (await p.evaluate(() => localStorage.getItem('ra_v1_receta_boveda'))) === null);
    await prueba(null, 'respaldo-ficticio-1', 100); await p.waitForFunction(() => !!localStorage.getItem('ra_v1_receta_boveda'), null, { timeout: 40000 }); await pausa(p, 500); ok('Con el respaldo, la cuenta vuelve y pide entrar', await seVe(p, '#vault-unlock-card'));
  } finally { fs.rmSync(f, { force: true }); }
};

recorridos.hub = async ({ p, ok, foto }) => {
  await p.goto(BASE + '/'); await pausa(p, 900);
  const r = await p.evaluate(() => ({
    claves: Object.keys(localStorage).filter((k) => !/theme|tyo_dark/.test(k)),
    sinCuenta: document.documentElement.dataset.sinCuenta,
    oauth: [...document.querySelectorAll('[data-hub-oauth]')].map((e) => e.getAttribute('data-hub-oauth')),
    hayBypass: !!document.querySelector('.casa-registro [data-casa-no]'),
    catVis: document.getElementById('spec-grid').getClientRects().length > 0,
    barra: getComputedStyle(document.querySelector('.ra-tabbar')).display
  }));
  await foto('nuevo');
  ok('Hub sin cuenta: pide crearla eligiendo quién eres; cero bypass, catálogo oculto y ningún botón que todavía no funcione',
    (await seVe(p, '.casa-registro')) && !r.claves.length && r.sinCuenta === '1' &&
    r.oauth.join(',') === 'google,apple,microsoft' && !(await seVe(p, '[data-hub-oauth]')) && !(await seVe(p, '#casa-correo')) && !r.hayBypass && !r.catVis && r.barra === 'none', r);
  ok('Cada opción de perfil dice qué te da', /Residente\s*Tu especialidad, tus pacientes y tus guardias/.test(await texto(p, '.casa-registro')));

  // ?apps sin cuenta tampoco deja entrar al catálogo
  await p.goto(BASE + '/?apps'); await pausa(p, 600);
  ok('«/?apps» sin cuenta sigue bloqueado en la puerta de acceso', (await seVe(p, '.casa-registro')) && !(await seVe(p, '#spec-grid')));

  // Abrir una app directa sin cuenta redirige a /acceso/?next=/apps/<id>/
  for (const id of ['tyo', 'mg', 'enarm', 'ritmo']) {
    await p.goto(BASE + '/apps/' + id + '/'); await pausa(p, 500);
    const u = new URL(p.url());
    ok(`Sin cuenta, /apps/${id}/ redirige a /acceso/ con next=/apps/${id}/`, u.pathname === '/acceso/' && u.searchParams.get('next') === `/apps/${id}/`, p.url());
  }
  const acc = await p.evaluate(() => ({ boton: document.getElementById('btn-auth-pin-account').getBoundingClientRect().bottom, alto: innerHeight, titulo: document.getElementById('auth-titulo').textContent }));
  ok('/acceso/ pone «Crear mi cuenta» en la primera pantalla y no enseña lo que todavía no funciona ni «entrar sin cuenta»',
    acc.boton < acc.alto && /Ritmo/.test(acc.titulo) && !(await seVe(p, '[data-oauth]')) && !(await seVe(p, '#reg-email')) && !(await seVe(p, '#login-email')) && !(await seVe(p, '#btn-auth-offline')), acc);

  // Pidió TyO sin cuenta: la crea con su PIN y llega a TyO, sin que le vuelvan a preguntar su especialidad
  await p.goto(BASE + '/apps/tyo/'); await p.waitForURL(/acceso/); await p.click('#btn-auth-pin-account'); await p.waitForSelector('[data-pr="rol"][data-r="residente"]'); await p.click('[data-pr="rol"][data-r="residente"]'); await pausa(p, 200);
  const salta = await seVe(p, '#pr-r-nombre'); await p.fill('#pr-r-nombre', 'Dra. Eva Prueba Gil'); await p.fill('#pr-r-pin', PIN); await p.fill('#pr-r-pin2', PIN); await p.click('#pr-r-ok'); await p.waitForSelector('#modal-recovery.open', { timeout: 20000 });
  await p.fill('#rec-confirm-4', (await p.textContent('#rec-code-display')).replace(/[^A-Z0-9]/gi, '').slice(-4)); await p.click('#btn-rec-ack'); await p.waitForURL(/apps\/tyo/, { timeout: 15000 }).catch(() => {}); await pausa(p, 900);
  ok('Quien pidió TyO llega a TyO al crear su cuenta, sin elegir otra vez su especialidad', salta && /\/apps\/tyo\/$/.test(p.url()) && (await p.evaluate(() => localStorage.getItem('ra_v1_principal_esp') === 'tyo' && !sessionStorage.getItem('ra_v1_post_auth_next'))), p.url());
  await p.evaluate(() => { localStorage.clear(); sessionStorage.clear(); });

  // Ya usaba una app y no tiene cuenta: la puerta le dice que lo suyo sigue ahí
  await p.evaluate(() => localStorage.setItem('ra_v1_mg_fichas', JSON.stringify([{ id: 'px_1', nombre: 'Rosa Ficticia Lara', edad: '61', peso: '58', dx: 'HTA' }]))); await p.goto(BASE + '/'); await pausa(p, 500); const enHub = await seVe(p, '.casa-datos'); await p.goto(BASE + '/acceso/'); await pausa(p, 300);
  ok('Si el equipo ya guarda pacientes, la portada y /acceso/ dicen que siguen ahí', enHub && (await seVe(p, '#auth-datos')));
  await p.evaluate(() => localStorage.clear());

  // Páginas públicas siguen abiertas sin cuenta
  for (const pub of ['/inicio/', '/citas/', '/diagnostico/']) {
    await p.goto(BASE + pub); await pausa(p, 500);
    ok(`Ruta pública ${pub} sigue abierta sin cuenta`, new URL(p.url()).pathname === pub, p.url());
  }

  // Con cuenta creada, el Hub lleva a la página principal y ?apps sí abre el catálogo; el candado ya no tiene «Usar las apps sin entrar»
  await registra(p, 'general', 'mg', 'Dr. Luis Prueba Soto', '1234567');
  const cae = async (u) => { await p.goto(BASE + u); await pausa(p, 1100); return /apps\/receta/.test(p.url()); };
  ok('Con cuenta, residentassist.app abre tu página principal', (await cae('/')) && (await cae('/?de=wa')));
  ok('Con cuenta, un enlace a una sección del Hub se respeta', !(await cae('/?r=1#sec-mas')));
  await p.goto(BASE + '/apps/receta/'); await pausa(p, 400);
  ok('Candado del Recetario sin escape «Usar las apps sin entrar»', (await seVe(p, '#vault-unlock-card')) && !(await seVe(p, '.pr-afuera')));
  await p.goto(BASE + '/?apps#sec-especialidades'); await pausa(p, 900);
  const vioCat = await seVe(p, '#spec-grid'), quedaEnHub = !(await cae('/'));
  ok('Con cuenta, /?apps abre el catálogo y muestra «Volver»', vioCat && quedaEnHub && (await seVe(p, '.casa-volver'))); await foto('volver');
  await p.click('#btn-casa-volver'); await pausa(p, 900);
  ok('«Volver» regresa, y el Hub vuelve a llevarte', /apps\/receta/.test(p.url()) && (await cae('/')));
};

/* Red lenta: cada .js tarda 6 s. La portada pregunta sin esperarlos y el Recetario avisa que está abriendo, sin enseñar la vista anterior */
recorridos.lenta = async ({ p, c, ok, foto }) => {
  await c.route(/\.js(\?|$)/, async (r) => { await new Promise((s) => setTimeout(s, 6000)); await r.continue().catch(() => {}); }); const clasica = (x = p) => x.evaluate(() => { const n = document.querySelector('.app-header .brand-left'); return !!n && n.getClientRects().length > 0 && getComputedStyle(n).visibility === 'visible'; });
  let t0 = Date.now(); await p.goto(BASE + '/', { waitUntil: 'commit' }); const sale = await p.waitForSelector('.casa-registro h3', { state: 'visible', timeout: 5500 }).then(() => Date.now() - t0, () => 0), antes = await p.evaluate(() => !window.RAPlans); if (!WK) await foto('portada'); ok('Con red lenta la portada pregunta sin esperar a los archivos', sale > 0 && sale < 5500 && antes, sale); /* en WebKit la foto espera a que todo termine */
  await p.click('.casa-roles a[href$="residente"]', { noWaitAfter: true }); await p.waitForURL(/apps\/receta/, { waitUntil: 'commit' }); t0 = Date.now(); await p.waitForFunction(() => document.documentElement.dataset.pr === 'espera' && document.body); await pausa(p, 4800);
  const r = await p.evaluate(() => ({ dice: getComputedStyle(document.documentElement, '::before').content, ve: getComputedStyle(document.documentElement, '::before').opacity, oscuro: document.body.classList.contains('dark') })); ok('El Recetario avisa que está abriendo y no enseña la vista anterior (antes salía a los 4 s)', /Abriendo tu página/.test(r.dice) && /La primera vez/.test(r.dice) && r.ve === '1' && r.oscuro && !(await clasica()), r); if (!WK) await foto('abriendo');
  await p.waitForFunction(() => /¿Cuál es tu especialidad\?/.test(document.body.innerText), null, { timeout: 30000 }); ok('Los 10 archivos bajan a la vez: abre en lo que tarda uno, no en lo que tardan todos', Date.now() - t0 < 20000 && (await p.evaluate(() => getComputedStyle(document.documentElement, '::before').content)) === 'none', Date.now() - t0);
  const c2 = await navegador.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' }), p2 = await c2.newPage(); await c2.route('**/principal.js*', (x) => x.abort()); await p2.goto(BASE + '/apps/receta/'); await pausa(p2, 2400);
  ok('Si la página principal no llega, sale la vista clásica', await clasica(p2), await p2.evaluate(() => document.documentElement.dataset.pr)); await c2.close();
};

recorridos.acceso = async ({ p, ok }) => {
  const revisa = (n) => p.evaluate((donde) => {
    const L = [], ve = (e) => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden' && !e.closest('[inert]'), raiz = [...document.querySelectorAll('.pr-velo.abierta .pr-hoja, #pr-panel.abierta, #pr-ingreso.abierta, #pr-consulta.abierta')].pop() || document;
    const nombre = (e) => (e.getAttribute('aria-label') || [...(e.labels || [])].map((l) => l.textContent).join(' ') || (e.getAttribute('aria-labelledby') || '').split(' ').map((i) => (document.getElementById(i) || {}).textContent || '').join(' ') || (/^(BUTTON|A|SUMMARY)$/.test(e.tagName) ? e.textContent : '')).trim();
    raiz.querySelectorAll('button, a[href], input:not([type=hidden]), textarea, select, summary').forEach((e) => { if (!ve(e)) return; const r = e.getBoundingClientRect(); if (!nombre(e)) L.push(donde + ' sin nombre: ' + e.outerHTML.slice(0, 80)); if (e.tagName === 'BUTTON' && Math.min(r.width, r.height) < 34 && !e.classList.contains('pr-liga')) L.push(donde + ' chico: ' + nombre(e).slice(0, 30)); });
    const color = (c) => { const m = c.match(/[\d.]+/g).map(Number), f = m.slice(0, 3).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return [0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2], m[3] === undefined ? 1 : m[3]]; };
    const fondo = (e) => { for (; e; e = e.parentElement) { const c = color(getComputedStyle(e).backgroundColor); if (c[1] > 0.95) return c[0]; } return color(getComputedStyle(document.body).backgroundColor)[0]; };
    raiz.querySelectorAll('[class*="pr-"], [class*="pr-"] *').forEach((e) => { if (!ve(e) || ![...e.childNodes].some((x) => x.nodeType === 3 && x.textContent.trim())) return; const a = color(getComputedStyle(e).color)[0], b = fondo(e), k = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); if (k < 4.5) L.push(donde + ' contraste ' + k.toFixed(1) + ': ' + e.textContent.trim().slice(0, 40)); });
    if (document.documentElement.scrollWidth > innerWidth + 1) L.push(donde + ' se desborda a lo ancho'); return [...new Set(L)];
  }, n);
  for (const tema of ['dark', 'light']) {
    let L = []; const y = async (n) => { L = L.concat(await revisa(n)); }; await p.goto(BASE + '/apps/receta/'); await p.evaluate((t) => { Object.keys(localStorage).forEach((k) => localStorage.removeItem(k)); localStorage.setItem('ra_v1_theme', t); }, tema); await p.reload(); await pausa(p, 400); await y('quién eres');
    await p.click('[data-r="general"]'); await pausa(p, 150); await y('especialidad'); await p.click('[data-pr="reg-esp"][data-e="mg"]'); await pausa(p, 150); await y('PIN'); await p.fill('#pr-r-nombre', 'Dr. Luis Prueba'); await p.fill('#pr-r-cedula', '1234567'); await p.fill('#pr-r-pin', PIN); await p.fill('#pr-r-pin2', PIN); await p.click('#pr-r-ok'); await codigo(p); await y('inicio');
    await p.click('[data-pr="nueva"]'); await pausa(p, 250); await y('paciente nuevo'); await p.keyboard.press('Escape'); await pausa(p, 150); await p.click('#pr-fab-ingreso'); await pausa(p, 250); await y('nuevo ingreso'); await p.keyboard.press('Escape'); await pausa(p, 150); await paciente(p, 'Rosa', 'Ficticia', 61, 74, 'sulfonamida'); await y('consulta'); await p.click('#pr-consulta .pr-esp'); await pausa(p, 250); await y('cambiar'); await p.keyboard.press('Escape'); await pausa(p, 150); await p.click('[data-pr="c-atras"]'); await pausa(p, 150);
    for (const t of ['pacientes', 'estudio', 'mas']) { await p.click(`.pr-nav [data-tab="${t}"]`); await pausa(p, 150); await y(t); } ok(`Nombres, tamaños, contraste y ancho en ${tema === 'dark' ? 'oscuro' : 'claro'}`, !L.length, L.slice(0, 6));
  }
};

recorridos.escritorio = async ({ p, ok }) => {
  await p.setViewportSize({ width: 1440, height: 900 });
  await p.goto(BASE + '/'); await pausa(p, 500);
  const hub2 = await p.evaluate(() => {
    const h = document.querySelector('#hub-casa h3').getBoundingClientRect(), panel = document.querySelector('#hub-casa .casa-panel').getBoundingClientRect();
    return { dosCols: panel.left > h.right + 16, overflow: document.documentElement.scrollWidth <= innerWidth + 1 };
  });
  ok('Escritorio 1440 px: primera visita del Hub en 2 columnas sin desbordamiento', hub2.dosCols && hub2.overflow, hub2);
  await registra(p, 'residente', 'tyo', 'Dra. Sofía Márquez', '1234567');
  await paciente(p, 'Juan', 'Ficticio Lara', 45, 80, 'betalactamico_penicilina');
  const cons = await p.evaluate(() => {
    const m = document.querySelector('.pr-c-main').getBoundingClientRect(), s = document.getElementById('pr-c-esp').getBoundingClientRect();
    return { dosCols: s.left > m.right + 10, altoNota: document.getElementById('pr-nota').getBoundingClientRect().height, overflow: document.documentElement.scrollWidth <= innerWidth + 1 };
  });
  ok('Escritorio 1440 px: Consulta en 2 columnas (nota amplia a la izquierda, especialidad a la derecha)', cons.dosCols && cons.altoNota >= 200 && cons.overflow, cons);
  await p.click('[data-pr="c-atras"]'); await pausa(p, 200);
  const ini = await p.evaluate(() => {
    const nav = document.querySelector('.pr-nav-brand').getBoundingClientRect(), main = document.querySelector('.pr-ini-main').getBoundingClientRect(), side = document.querySelector('.pr-ini-side').getBoundingClientRect();
    const fab = document.getElementById('pr-fab-ingreso').getBoundingClientRect();
    return { marcaNav: nav.height > 20, dosCols: side.left > main.right + 10, fabOk: fab.width >= 52 && innerWidth - fab.right <= 44 && innerHeight - fab.bottom <= 44, overflow: document.documentElement.scrollWidth <= innerWidth + 1 };
  });
  ok('Escritorio 1440 px: barra lateral con R de Esculapio, Inicio en 2 columnas y botón (+) abajo a la derecha', ini.marcaNav && ini.dosCols && ini.fabOk && ini.overflow, ini);
  await p.click('.pr-nav [data-tab="estudio"]'); await pausa(p, 150);
  const est = await p.evaluate(() => {
    const h = document.querySelector('.pr-est-hero').getBoundingClientRect(), l = document.querySelector('#pr-estudio .pr-lista').getBoundingClientRect();
    return { dosCols: l.left > h.right + 10, overflow: document.documentElement.scrollWidth <= innerWidth + 1 };
  });
  await p.click('.pr-nav [data-tab="mas"]'); await pausa(p, 150);
  const mas = await p.evaluate(() => {
    const ls = [...document.querySelectorAll('#pr-mas .pr-lista')].map((e) => e.getBoundingClientRect());
    return { dosCols: ls.length === 2 && ls[1].left > ls[0].right + 10, overflow: document.documentElement.scrollWidth <= innerWidth + 1 };
  });
  ok('Escritorio 1440 px: Estudio y Más en 2 columnas sin desbordamiento', est.dosCols && est.overflow && mas.dosCols && mas.overflow, { est, mas });
};

/* v1.74 · Botón (+) de Nuevo ingreso en la página principal para cualquier especialidad */
recorridos.ingreso = async ({ p, ok, foto }) => {
  await registra(p, 'residente', 'mi', 'Dra. Sofía Márquez', '1234567');
  const fabEnTabs = [];
  for (const tab of ['inicio', 'pacientes', 'estudio', 'mas']) {
    if (tab !== 'inicio') { await p.click(`.pr-nav [data-tab="${tab}"]`); await pausa(p, 120); }
    const m = await p.evaluate(() => {
      const b = document.getElementById('pr-fab-ingreso'), r = b && b.getBoundingClientRect(), nav = document.getElementById('pr-nav').getBoundingClientRect();
      return !!r && r.width >= 52 && r.height >= 52 && r.right <= innerWidth && r.bottom <= nav.top + 2;
    });
    fabEnTabs.push(m);
  }
  await p.click('.pr-nav [data-tab="inicio"]'); await pausa(p, 120);
  ok('Botón (+) visible abajo a la derecha (arriba de la barra) en Inicio, Pacientes, Estudio y Más aunque la especialidad sea MI (no solo TyO)', fabEnTabs.every(Boolean), fabEnTabs);
  await p.click('#pr-fab-ingreso'); await pausa(p, 250);
  const tAb = await texto(p, '#pr-ingreso');
  ok('Tocar (+) abre «Nuevo ingreso» con la especialidad elegida y esconde el (+)', (await capas(p)) === 'pr-ingreso' && !(await seVe(p, '#pr-fab-ingreso')) && /Medicina Interna/.test(tAb) && /Guardar y abrir MI Assist/.test(tAb));
  await foto('ni_abierto');
  await p.click('#pr-ni-save'); await pausa(p, 120);
  ok('Vacía no se guarda y avisa qué falta', /Escribe nombre y apellidos/.test(await texto(p, '#pr-ni-error')));
  await p.fill('#pr-ni-cap-t', 'Rosa Pérez López 61 F 58 kg 155 cm cama 4 alergia penicilina neumonía adquirida');
  await pausa(p, 350);
  const auto = await p.evaluate(() => ({
    nom: document.getElementById('pr-ni-nom').value,
    ape: document.getElementById('pr-ni-ape').value,
    edad: document.getElementById('pr-ni-edad').value,
    sexo: document.getElementById('pr-ni-sexo').value,
    peso: document.getElementById('pr-ni-peso').value,
    talla: document.getElementById('pr-ni-talla').value,
    imc: document.getElementById('pr-ni-imc').textContent,
    alEst: document.getElementById('pr-ni-al-est').value,
    pen: document.querySelector('#pr-ni-form [data-al="betalactamico_penicilina"]').getAttribute('aria-pressed'),
    embVis: !document.getElementById('pr-ni-emb-wrap').classList.contains('hidden'),
    dx: document.getElementById('pr-ni-dx').value
  }));
  ok('«Escríbelo todo junto» rellena ficha, IMC, alergia RIS (Penicilinas), diagnóstico y muestra embarazo en mujeres', auto.nom === 'Rosa' && /Pérez López/.test(auto.ape) && auto.edad === '61' && auto.sexo === 'F' && auto.peso === '58' && auto.talla === '155' && /24\.1/.test(auto.imc) && auto.alEst === 'si' && auto.pen === 'true' && auto.embVis && /neumonía/i.test(auto.dx), auto);
  await p.keyboard.press('Escape'); await pausa(p, 150);
  await p.click('#pr-fab-ingreso'); await pausa(p, 200);
  ok('Al cerrar y volver a abrir, lo escrito sigue ahí', (await p.inputValue('#pr-ni-nom')) === 'Rosa');
  await p.click('[data-pr="ni-limpiar"]'); await pausa(p, 120);
  ok('«Limpiar hoja» la deja en blanco', (await p.inputValue('#pr-ni-nom')) === '' && (await p.inputValue('#pr-ni-cap-t')) === '');
  await p.fill('#pr-ni-cap-t', 'Rosa Pérez López 61 F 58 kg 155 cm cama 4 alergia penicilina neumonía adquirida');
  await pausa(p, 350);
  await p.fill('#pr-ni-peso', '999'); await p.click('#pr-ni-save'); await pausa(p, 120);
  ok('Valores fuera de rango no se guardan', /fuera de rango/.test(await texto(p, '#pr-ni-error')));
  await p.fill('#pr-ni-peso', '58');
  await p.fill('#pr-ni-motivo', 'Disnea y fiebre');
  await p.click('#pr-ni-form [data-pr="ni-cron"][data-v="HAS"]');
  await p.fill('#pr-ni-ta', '130/80'); await p.fill('#pr-ni-fc', '92');
  await p.click('#pr-ni-neg'); await p.click('#pr-ni-ef-ok');
  await p.fill('#pr-ni-plan', 'Ceftriaxona IV y oxígeno');
  await p.click('#pr-ni-save');
  await p.waitForSelector('#modal-expediente.open', { timeout: 15000 }); await pausa(p, 300);
  const expTxt = await texto(p, '#modal-expediente');
  const enClaro = await p.evaluate(() => Object.keys(localStorage).some((k) => /Rosa|Pérez/i.test(localStorage.getItem(k) || '')));
  ok('«Guardar ingreso» guarda paciente y HC-000001 cifrados y abre su Expediente con alergias a la vista', /Rosa Pérez López/.test(expTxt) && /Penicilinas/.test(expTxt) && /HC-000001/.test(expTxt) && !enClaro, { enClaro, exp: expTxt.slice(0, 180) });
  await cierraExpediente(p); await pausa(p, 200);
  /* Cambia de especialidad a Pediatría: el (+) sigue ahí y «Guardar y abrir Pedi Assist» lleva al paciente directo adentro */
  await p.click('#pr-cab .pr-esp'); await pausa(p, 150);
  await p.click('[data-pr="elegir-esp"][data-e="pedi"]'); await pausa(p, 250);
  await p.click('#pr-fab-ingreso'); await pausa(p, 250);
  ok('Al cambiar a Pediatría, el (+) abre la hoja adaptada a Pediatría', /Pediatría/.test(await texto(p, '#pr-ingreso')) && /Guardar y abrir Pedi Assist/.test(await texto(p, '#pr-ingreso')));
  await p.fill('#pr-ni-cap-t', 'Mateo Ruiz Soto 3 años 14.5 kg M niega alergias crup leve');
  await pausa(p, 350);
  await p.click('#pr-ni-save-app');
  await abierta(p, '/pedi/'); await pausa(p, 500);
  const tiraPedi = await texto(p, '#pr-p-tira');
  const chipPedi = await dentro(p, 'pedi').evaluate(() => (document.querySelector('#px-chip-label, #px-chip-lbl') || {}).textContent || '');
  ok('«Guardar y abrir Pedi Assist» guarda el ingreso y abre Pedi Assist con el paciente ya cargado adentro', /Mateo Ruiz Soto/.test(tiraPedi) && !/no tiene a este/.test(tiraPedi) && /M\.?R\.?S\.?/.test(chipPedi), { tiraPedi, chipPedi });
};

/* Las 15 apps: cada herramienta queda a la vista, sin errores. Se reparten en tres médicos para no tardar */
[['mg', 'pedi', 'gyo', 'mi', 'cx'], ['tyo', 'urg', 'anest', 'uci', 'psiq'], ['geri', 'orl', 'oftalmo', 'derma', 'radio']].forEach((apps, g) => {
  recorridos['herramientas' + (g + 1)] = async ({ p, ok, foto }) => {
    await registra(p, 'general', apps[0], 'Dr. Uno Prueba', '1234567'); await paciente(p, 'Ana', 'Ficticia Uno', 34, 60); let vistas = 0; const fuera = [];
    for (const app of apps) {
      if (app !== apps[0]) { await p.click('#pr-consulta .pr-esp'); await pausa(p, 150); await p.click(`[data-pr="elegir-esp"][data-e="${app}"]`); await pausa(p, 200); }
      for (const i of process.env.TODAS ? [0, 1, 2, 3, 4, 5] : [1, 4]) {
        const n = await p.textContent(`#pr-consulta [data-pr="herr"][data-i="${i}"]`); await herramienta(p, app, i); await foto(app + i); vistas++;
        const r = await dentro(p, app).evaluate(() => { const t = document.querySelector('.tab-panel.active'), h = [...t.querySelectorAll('.calc-panel.active, .subpanel.active, #motor-stage')].find((x) => x.offsetParent); if (!h) return t.id; const y = Math.round(h.getBoundingClientRect().top - document.querySelector('header').getBoundingClientRect().bottom); return y >= -2 && y < innerHeight - 260 ? '' : h.id + ' a ' + y + ' px'; });
        if (r && !(/^tab-(notas|rx|inf|more)$/.test(r) && /Nota|Evolución|expuesta|Noradrenalina|Audiometría/.test(n))) fuera.push(`${app} «${n}»: ${r}`); await p.click('[data-pr="p-atras"]'); await pausa(p, 80);
      }
    }
    ok(`${vistas} herramientas de ${apps.join(', ')} quedan a la vista`, !fuera.length, fuera);
    // Otro paciente, las mismas cinco apps: ninguna se queda con el anterior
    await p.click('[data-pr="c-atras"]'); await pausa(p, 200); await paciente(p, 'Memo', 'Inventado Cruz', 30, 90); const mal2 = [];
    for (const app of [...apps].reverse()) {
      await p.click('#pr-consulta .pr-esp'); await pausa(p, 150); await p.click(`[data-pr="elegir-esp"][data-e="${app}"]`); await pausa(p, 150); await p.click('.pr-cuerpo [data-pr="app"]'); await abierta(p, `/${app}/`);
      const r = await dentro(p, app).evaluate(() => (document.querySelector('#px-chip-label, #px-chip-lbl') || document.querySelector('.px-strip')).textContent.replace(/\s+/g, ' ').trim().slice(0, 40)); if (!/^M\.?I\.?(C\.?)?( |$|·)/.test(r) || /no tiene a este/.test(await texto(p, '#pr-p-tira'))) mal2.push(app + ': ' + r); await p.click('[data-pr="p-atras"]'); await pausa(p, 80);
    }
    ok(`Y con otro paciente, las ${apps.length} cambian al nuevo`, !mal2.length, mal2);
  };
});

/* ---------- Correr ---------- */
(async () => {
  navegador = await launch({ principal: true });
  const pide = process.argv.slice(2), nombres = Object.keys(recorridos).filter((n) => (!pide.length || pide.includes(n)) && !(WK && /^(sininternet|muesca)$/.test(n))), t0 = Date.now();
  if (FOTOS) fs.mkdirSync(FOTOS, { recursive: true });
  await Promise.all(Array.from({ length: Number(process.env.JUNTOS || (WK ? 3 : 5)) }, async () => {
    while (nombres.length) {
      const nombre = nombres.shift(), L = [], errores = [];
      const c = await navegador.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: !WK, acceptDownloads: true, serviceWorkers: nombre === 'sininternet' ? 'allow' : 'block' }), p = await c.newPage();
      p.setDefaultTimeout(WK ? 20000 : 10000); p.on('pageerror', (e) => errores.push(e.message.slice(0, 160)));
      const ok = (que, si, dato) => { if (si) bien++; else mal++; L.push((si ? '✅ ' : '❌ ') + que + (si || dato === undefined ? '' : '  — ' + String(typeof dato === 'string' ? dato : JSON.stringify(dato)).replace(/\s+/g, ' ').slice(0, 300))); };
      const foto = (n) => (FOTOS ? p.screenshot({ path: path.join(FOTOS, nombre + '_' + n + '.png') }) : Promise.resolve());
      try { await recorridos[nombre]({ p, c, ok, foto }); } catch (e) { ok('Se detuvo: ' + e.message.split('\n').slice(0, 3).join(' ').slice(0, 220), false); await foto('falla').catch(() => {}); }
      if (errores.length) ok('Sin errores de JavaScript', false, errores.slice(0, 3));
      salida.push('\n' + nombre + '\n' + L.join('\n')); await c.close();
    }
  }));
  await navegador.close();
  console.log(salida.join('\n') + `\n\n${mal ? '❌' : '✅'} ${bien}/${bien + mal} en ${Math.round((Date.now() - t0) / 1000)} s`);
  process.exit(mal ? 1 : 0);
})();
