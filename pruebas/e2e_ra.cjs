// Resident Assist v0.17: Hub + 20 apps en un solo origen + puente local (pruebas/puente_local.mjs). Uso: node pruebas/e2e_ra.cjs
const { launch } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111', PUENTE = process.env.PUENTE || 'http://localhost:8788', TOKEN = 'token-ra-prueba-0123456789';
const irA = async (pg, v) => { const t = pg.locator('.ra-tab[data-ra-tab="' + v + '"]'); if (await t.isVisible().catch(() => false)) await t.click(); }; // Hub v0.29: pestañas en < 860 px
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };
(async () => {
  const b = await launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  const errs = [];
  const page = async (path) => { const p = await ctx.newPage(); p.on('pageerror', (e) => errs.push(path + ': ' + e.message)); await p.goto(BASE + path); await p.waitForTimeout(800); return p; };
  const ls = async (p) => p.evaluate(() => Object.fromEntries(Object.keys(localStorage).map((k) => [k, localStorage.getItem(k)])));

  const hub = await page('/');
  const info = await hub.evaluate(() => ({ live: document.getElementById('stat-live').textContent, links: [...document.querySelectorAll('[data-launch]')].map((a) => a.getAttribute('href')), ver: document.querySelector('.ver-pill').textContent }));
  ok('Hub v0.48 con 21 activas', info.live === '21' && /v0\.48/.test(info.ver), info.live + ' ' + info.ver);
  for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo', 'orl', 'oftalmo', 'radio', 'derma', 'uci', 'receta', 'tyo', 'study', 'enarm', 'usmle', 'mir']) ok('Hub enlaza ./apps/' + id + '/', info.links.includes('./apps/' + id + '/'));
  ok('Ninguna tarjeta del Hub enlaza fuera del origen', info.links.every((h) => h.startsWith('./') || h.startsWith('/')), info.links.join(', '));
  await hub.click('#btn-settings'); await hub.waitForTimeout(300);
  await hub.fill('#g-med-nombre', 'Dr. Prueba Hub'); await hub.fill('#g-med-cedula', '7654321'); await hub.click('#btn-save-med');
  await hub.fill('#g-proxy-url', PUENTE); await hub.fill('#g-proxy-token', TOKEN); await hub.click('#btn-save-proxy');
  await hub.click('#btn-test-proxy'); await hub.waitForFunction(() => /Puente activo|error|falla/i.test((document.getElementById('g-proxy-status') || {}).textContent || ''), null, { timeout: 8000 }).catch(() => {});
  ok('Puente v33 responde con geriatría', /geriatria/.test(await hub.locator('#g-proxy-status').textContent()));
  await hub.click('#btn-close-settings');
  await hub.click('#btn-cie10'); await hub.waitForSelector('#modal-cie10.open', { timeout: 4000 });
  await hub.waitForFunction(() => !!window.RACIE10 && document.querySelectorAll('#cie10-chapter option').length > 1, null, { timeout: 4000 });
  await hub.fill('#cie10-search', 'DM2'); await hub.waitForTimeout(200);
  const cieHubTxt = await hub.textContent('#cie10-results');
  await hub.selectOption('#cie10-chapter', 'IV'); await hub.waitForTimeout(150);
  const cieHubChapTxt = await hub.textContent('#cie10-results');
  ok('Hub v0.13: Biblioteca CIE-10 busca DM2 (E11.9) y filtra por capítulo OMS', /E11\.9/.test(cieHubTxt) && /Cap\. IV/.test(cieHubChapTxt));
  await hub.selectOption('#cie10-chapter', '');
  await hub.click('#btn-close-cie10');
  await irA(hub, 'mas');
  await hub.click('#btn-open-dgis'); await hub.waitForSelector('#modal-dgis.open', { timeout: 4000 });
  await hub.fill('#dgis-cie9-q', '47.01'); await hub.waitForTimeout(100);
  const dgisCie9Txt = await hub.textContent('#dgis-cie9-results');
  await hub.click('#modal-dgis [data-dgis-tab="clues"]');
  await hub.fill('#dgis-clues-in', 'GTSSA001234'); await hub.waitForTimeout(100);
  const dgisCluesTxt = await hub.textContent('#dgis-clues-out');
  await hub.click('#modal-dgis [data-dgis-tab="cnis"]');
  await hub.fill('#dgis-cnis-q', '010.000.0104.00'); await hub.waitForTimeout(100);
  const dgisCnisTxt = await hub.textContent('#dgis-cnis-results');
  await hub.click('#btn-close-dgis');
  ok('Hub v0.29: Catálogos DGIS offline (CIE-9-MC 47.01, CLUES GTSSA001234 y CNIS 010.000.0104.00)', /Apendicectomia/i.test(dgisCie9Txt) && /Guanajuato/.test(dgisCluesTxt) && /Paracetamol/i.test(dgisCnisTxt));

  // Rol desde MG
  const mg = await page('/apps/mg/');
  const abreGrupoMg = (pg, id) => pg.evaluate((g) => { const el = document.getElementById(g); if (el && el.classList.contains('mg-folded')) el.previousElementSibling.click(); }, id);
  await mg.evaluate(() => { document.getElementById('rol-cada').value = '3'; document.getElementById('rol-inicio').value = '2026-12-03'; document.getElementById('rol-nombre').value = 'A-C'; document.getElementById('btn-rol-save').click(); });
  await mg.click('#btn-new-patient'); await mg.waitForTimeout(250);
  await mg.fill('#ficha-nombre', 'Juana Mg Uno'); await mg.fill('#ficha-folio', 'EXP-77123'); await mg.click('#btn-ficha-hc'); await mg.waitForSelector('#modal-hc.open', { timeout: 5000 });
  await mg.click('#hc-nav [data-hc-jump="diagnosticos"]'); await mg.waitForTimeout(150);
  await mg.click('details[data-sec="diagnosticos"] [data-hc-add="diagnosticos"]'); await mg.waitForTimeout(150);
  await mg.fill('input[data-hc="diagnosticos.0.texto"]', 'HTA');
  await mg.waitForSelector('.ra-cie10-menu .ra-cie10-opt', { timeout: 4000 });
  await mg.locator('.ra-cie10-menu .ra-cie10-opt', { hasText: 'I10' }).first().click();
  const mgHcCie = await mg.evaluate(() => ({
    dx: (document.querySelector('input[data-hc="diagnosticos.0.texto"]') || {}).value || '',
    cod: (document.querySelector('input[data-hc="diagnosticos.0.cie10.codigo"]') || {}).value || '',
    txt: (document.querySelector('input[data-hc="diagnosticos.0.cie10.texto"]') || {}).value || ''
  }));
  ok('MG v1.6.3: Historia Clínica Diagnósticos autocompleta CIE-10 (HTA → I10)', mgHcCie.cod === 'I10' && /Hipertensi/i.test(mgHcCie.dx) && mgHcCie.txt === mgHcCie.dx, JSON.stringify(mgHcCie));
  await mg.click('#btn-close-hc'); await mg.waitForTimeout(250);
  // MG v1.5.4 (anonimizado estricto): con el puente local, el POST real no lleva nombre, CURP, teléfono ni folio; hay vista previa
  const mgPosts = []; mg.on('request', (q) => { if (q.method() === 'POST' && q.url().startsWith(PUENTE)) mgPosts.push(q.postData() || ''); });
  await mg.evaluate(() => { const t = document.getElementById('nota-input'); t.value = 'Paciente Juana Mg Uno, Exp. EXP-77123, CURP XEXX010101MNEXXXA4, tel 449 000 00 00. Dolor lumbar, TA 120/80'; t.dispatchEvent(new Event('input', { bubbles: true })); document.getElementById('btn-format-local').click(); });
  await mg.evaluate(() => document.getElementById('btn-format-ai').click());
  await mg.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const mgPrev = await mg.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('MG v1.5.4: la vista previa «Esto es lo que va a la IA» se abre antes de enviar y no hay POST aún', mgPrev.open && /\[CURP\]/.test(mgPrev.txt) && mgPosts.length === 0, mgPrev.txt.slice(0, 160));
  await mg.evaluate(() => document.getElementById('btn-ai-preview-send').click()); await mg.waitForSelector('#modal-ai-diff.open', { timeout: 8000 }).catch(() => {}); /* el puente local a veces tarda > 1.5 s */
  ok('MG v1.5.4: el POST al puente no lleva nombre, CURP, teléfono ni folio', mgPosts.length >= 1 && !mgPosts.some((p) => /juana|mg uno|xexx0101|449 ?000|4490000000|77123/i.test(p)), mgPosts.map((p) => p.slice(0, 200)).join(' || '));
  await mg.evaluate(() => { document.getElementById('modal-ai-diff').classList.remove('open'); });
  // MG v1.6.12: 65 plantillas por especialidad en tab-rx (filtro Derma=7, TyO=7, modal, carga y borrador)
  await mg.click('[data-tab="tab-rx"]'); await mg.waitForTimeout(200);
  await mg.selectOption('#mg-tpl-esp', 'derma'); await mg.waitForTimeout(100);
  const mgDermaN = await mg.evaluate(() => document.querySelectorAll('#mg-tpl-list .mg-tpl-row').length);
  await mg.selectOption('#mg-tpl-esp', 'tyo'); await mg.waitForTimeout(100);
  const mgTyoN = await mg.evaluate(() => document.querySelectorAll('#mg-tpl-list .mg-tpl-row').length);
  await mg.selectOption('#mg-tpl-esp', 'derma'); await mg.waitForTimeout(100);
  await mg.click('#mg-tpl-list [data-tpl-id="derma_acne"]');
  await mg.waitForSelector('#modal-mg-tpl.open', { timeout: 4000 });
  await mg.click('#btn-mg-tpl-load'); await mg.waitForTimeout(150);
  const mgTplRes = await mg.evaluate(() => ({ items: document.querySelectorAll('#rx-receta-items .rx-item').length, btnDis: document.getElementById('btn-receta-recetario').disabled, selOpts: document.getElementById('mg-tpl-esp').options.length }));
  ok('MG v1.28: 222 plantillas en 15 especialidades (#mg-tpl-esp Derma 15, TyO 13) y carga a receta con envío al Recetario', mgDermaN === 15 && mgTyoN === 13 && mgTplRes.selOpts === 16 && mgTplRes.items >= 1 && !mgTplRes.btnDis, JSON.stringify({ mgDermaN, mgTyoN, mgTplRes }));

  // Urg
  const urg = await page('/apps/urg/');
  const u = await urg.evaluate(() => ({ name: document.getElementById('doc-name').value, ced: document.getElementById('doc-ced').value, url: document.getElementById('ai-url').value, pat: document.getElementById('rol-pattern').value, anc: document.getElementById('rol-anchor').value }));
  ok('Urg ve el perfil del Hub', u.name === 'Dr. Prueba Hub' && u.ced === '7654321', JSON.stringify(u));
  ok('Urg ve el puente del Hub', u.url === PUENTE);
  ok('Urg ve el rol guardado en MG', u.pat === '3' && u.anc === '2026-12-03');
  await urg.evaluate(() => { document.getElementById('note-final-text').value = 'Paciente: Juan Perez Gomez, masculino con dolor torácico.'; document.getElementById('btn-note-ai').click(); });
  await urg.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const urgPrev = await urg.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Urg v1.4: abre vista previa «Esto es lo que va a la IA» con iniciales (J.P.G.) antes de enviar', urgPrev.open && /J\.P\.G\./.test(urgPrev.txt) && !/Juan Perez/i.test(urgPrev.txt), urgPrev.txt);
  await urg.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await urg.waitForFunction(() => ((document.getElementById('ai-diff-after') || {}).value || '').length > 0, null, { timeout: 8000 }).catch(() => {});
  const after = await urg.evaluate(() => document.getElementById('ai-diff-after').value);
  ok('Urg pule la nota con el puente v33 (antes fallaba: mandaba «note»)', /Nota pulida por IA \(Urgencias/.test(after), after);

  // Urg Vision IA: foto generada en el propio navegador (1200x900), recorte + candado de privacidad + envío
  const jpegBase64 = await urg.evaluate(() => {
    const c = document.createElement('canvas'); c.width = 1200; c.height = 900;
    const ctx = c.getContext('2d'); ctx.fillStyle = '#336699'; ctx.fillRect(0, 0, 1200, 900);
    ctx.fillStyle = '#fff'; ctx.fillRect(100, 100, 300, 200);
    return c.toDataURL('image/jpeg', 0.9).split(',')[1];
  });
  const jpegBuffer = Buffer.from(jpegBase64, 'base64');
  await urg.setInputFiles('#vision-file', { name: 'ecg-prueba.jpg', mimeType: 'image/jpeg', buffer: jpegBuffer });
  await urg.waitForTimeout(400);
  ok('Urg abre la hoja de privacidad de Vision IA con el recorte', await urg.evaluate(() => document.getElementById('modal-vision-privacy').classList.contains('open')));
  ok('Urg: enviar queda deshabilitado hasta marcar la casilla', await urg.evaluate(() => document.getElementById('btn-vision-privacy-send').disabled));
  await urg.fill('#vision-privacy-ctx', 'Paciente: Juan Perez Gomez, masc 58a dolor torácico');
  await urg.check('#vision-privacy-ok');
  ok('Urg: enviar se habilita tras marcar la casilla', !(await urg.evaluate(() => document.getElementById('btn-vision-privacy-send').disabled)));
  await urg.click('#btn-vision-privacy-send');
  await urg.waitForTimeout(1500);
  ok('Urg: la hoja de privacidad se cierra tras enviar', !(await urg.evaluate(() => document.getElementById('modal-vision-privacy').classList.contains('open'))));
  const visionLsAfterSend = await ls(urg);
  const dataImgLeak = Object.values(visionLsAfterSend).filter((v) => typeof v === 'string' && v.indexOf('data:image') !== -1);
  ok('Urg: ninguna clave de localStorage contiene "data:image" tras enviar', dataImgLeak.length === 0, dataImgLeak.join(' | '));

  // Geri
  const geri = await page('/apps/geri/');
  const g = await geri.evaluate(() => ({ name: document.getElementById('cfg-doc-nombre').value, url: document.getElementById('cfg-ai-url').value, freq: document.getElementById('rol-freq').value, start: document.getElementById('rol-start').value }));
  ok('Geri ve perfil, puente y rol compartidos', g.name === 'Dr. Prueba Hub' && g.url === PUENTE && g.freq === '3' && g.start === '2026-12-03', JSON.stringify(g));
  await geri.evaluate(() => { document.getElementById('rol-sede').value = 'Piso 3'; document.getElementById('btn-rol-save').click(); });
  await geri.waitForTimeout(200);
  const rol = JSON.parse((await ls(geri)).ra_v1_rol);
  ok('El rol guardado en Geri conserva lo de MG y lo lee MG', rol.nombre === 'A-C' && rol.cada === 3 && rol.inicio === '2026-12-03' && rol.sede === 'Piso 3', JSON.stringify(rol));
  await geri.evaluate(() => { document.getElementById('nota-output').value = 'Barthel 60/100, CAM negativo.'; document.getElementById('btn-nota-ai').click(); });
  await geri.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const geriPrev = await geri.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Geri v1.4: abre vista previa «Esto es lo que va a la IA» antes de enviar', geriPrev.open && /Barthel 60\/100/.test(geriPrev.txt), geriPrev.txt);
  await geri.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await geri.waitForTimeout(1500);
  ok('Geri pule la nota con el prompt de Geriatría', /Nota pulida por IA \(Geriatría/.test(await geri.inputValue('#nota-output')), await geri.inputValue('#nota-output'));

  // Anest
  const anest = await page('/apps/anest/');
  await anest.click('#btn-settings'); await anest.waitForTimeout(300);
  const a = await anest.evaluate(() => ({ med: document.getElementById('s-medico').value, url: document.getElementById('s-proxy-url').value, bg: getComputedStyle(document.body).backgroundColor }));
  ok('Anest ve perfil y puente del Hub', a.med === 'Dr. Prueba Hub' && a.url === PUENTE, JSON.stringify(a));
  ok('Anest con fondo Base44 (#0b0b0c)', a.bg === 'rgb(11, 11, 12)', a.bg);
  await anest.evaluate(() => document.querySelectorAll('.modal.open, .modal-backdrop.open, .sheet.open').forEach((m) => m.classList.remove('open')));
  await anest.evaluate(() => { document.getElementById('s-ced').value = '1112223'; });
  await anest.evaluate(() => { const b = document.getElementById('btn-save-settings') || [...document.querySelectorAll('#modal-settings button')].find((x) => /Guardar/.test(x.textContent)); b && b.click(); });
  await anest.waitForTimeout(200);
  await anest.evaluate(() => { document.getElementById('nota-editor').value = 'ASA II, Mallampati II, inducción sin incidentes.'; document.getElementById('btn-nota-ai').click(); });
  await anest.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const anPrev = await anest.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Anest v1.5: abre vista previa «Esto es lo que va a la IA» antes de enviar', anPrev.open && /ASA II/.test(anPrev.txt), anPrev.txt);
  await anest.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await anest.waitForTimeout(1500);

  // TyO dentro del origen: sus claves tyo_ y el puente que le deja el Hub
  const tyo = await page('/apps/tyo/');
  const t = await tyo.evaluate(() => ({ title: document.title, proxy: localStorage.getItem('tyo_proxy_url'), med: localStorage.getItem('tyo_medico') }));
  ok('TyO v69 abre en apps/tyo/ y ve el perfil y puente que dejó el Hub (tyo_*)', /TyO Assist/.test(t.title) && t.proxy === PUENTE && t.med === 'Dr. Prueba Hub', JSON.stringify(t));
  // TyO v81: clasificación de fracturas con Atlas Anatómico Neurovascular HD (Nano Banana 3), comparativa, SVG, zoom modal y envío a nota
  await tyo.click('[data-qact="calc-clasif"]');
  await tyo.waitForSelector('#calc-clasif.active #clf-svg-wrap img.clf-nb-img', { timeout: 6000 });
  await tyo.fill('#clf-search', 'schatzker');
  await tyo.waitForSelector('#clf-list button[data-clfid="schatzker"]', { timeout: 4000 });
  await tyo.click('#clf-list button[data-clfid="schatzker"]');
  await tyo.click('#clf-subtypes button[data-subidx="1"]');
  await tyo.waitForFunction(() => {
    const img = document.querySelector('#clf-svg-wrap img.clf-nb-img');
    return !!img && img.complete && img.naturalWidth > 200 && /schatzker-2\.webp$/.test(img.getAttribute('src') || '');
  }, { timeout: 5000 });
  const clfHdOk = await tyo.evaluate(() => {
    const img = document.querySelector('#clf-svg-wrap img.clf-nb-img');
    const nv = (document.getElementById('clf-neurovasc') || {}).textContent || '';
    return !!img && img.complete && img.naturalWidth > 200 && /schatzker-2\.webp$/.test(img.getAttribute('src') || '') && /poplítea/i.test(nv) && /peroneo/i.test(nv);
  });
  await tyo.click('#clf-view-tabs button[data-clf-view="grid"]');
  await tyo.waitForSelector('#clf-svg-wrap .clf-grid-cell', { timeout: 4000 });
  await tyo.click('#clf-view-tabs button[data-clf-view="svg"]');
  await tyo.waitForSelector('#clf-svg-wrap svg[viewBox="0 0 360 220"]', { timeout: 4000 });
  await tyo.click('#clf-view-tabs button[data-clf-view="hd"]');
  await tyo.click('#btn-clf-zoom');
  await tyo.waitForSelector('#modal-clf-zoom.open #clf-zoom-svg-wrap img.clf-nb-img', { timeout: 4000 });
  await tyo.click('#btn-close-clf-zoom');
  const clfNotaLen = await tyo.evaluate(() => { document.getElementById('btn-clf-note').click(); return document.getElementById('nota-input').value; });
  ok('TyO v81: Clasificación de fracturas abre Atlas HD (vasos/nervios), compara subtipos, alterna SVG 360x220, amplía modal y envía a nota', clfHdOk && /CLASIFICACIÓN DE FRACTURA/.test(clfNotaLen) && /Schatzker/.test(clfNotaLen));

  // Hub v0.18 + Ritmo v1.1: barra #hub-ritmo-bar, widget #btn-ra-ritmo en MG y flujo completo con Ritmo
  const hubRitmoOk = await hub.evaluate(() => !!document.getElementById('hub-ritmo-bar') && !!document.getElementById('btn-hub-ritmo-add') && typeof window.RARitmo === 'object');
  ok('Hub v0.18 carga RARitmo 1.0 y muestra barra #hub-ritmo-bar', hubRitmoOk);

  // MG Assist: botón #btn-ra-ritmo abre #ra-ritmo-sheet y guarda recordatorio sin PII hacia Ritmo
  await mg.waitForSelector('#btn-ra-ritmo', { timeout: 6000 });
  await mg.click('#btn-ra-ritmo');
  await mg.waitForSelector('#ra-ritmo-sheet.open #ra-r-f-title', { timeout: 4000 });
  await mg.fill('#ra-r-f-title', 'Repasar guía E2E MG');
  await mg.click('#ra-r-save-btn');
  await mg.waitForTimeout(250);
  await mg.click('#ra-r-sheet-x');

  // Ritmo v2.2: rol compartido, enlace a MG, calendario de Guardias y 50/50 pruebas (lo demás, en e2e_ritmo_v20.cjs)
  const ritmo = await page('/apps/ritmo/');
  const r = await ritmo.evaluate(async () => {
    const t = document.title;
    const cn = window.RITMO_CFG && window.RITMO_CFG.cacheName;
    const gTxt = (document.getElementById('guardiaBanner') || {}).textContent || '';
    const actsTxt = ['daySections', 'nowCard'].map((x) => (document.getElementById(x) || {}).textContent || '').join(' ');
    const st = window.RITMO_SELF_TEST ? await window.RITMO_SELF_TEST() : [];
    const okCount = st.filter((x) => x.pass).length;
    return { title: t, cacheName: cn, gTxt, actsTxt, self: okCount + '/' + st.length };
  });
  await ritmo.click('.dock-tab[data-view="viewGuardias"]');
  await ritmo.waitForSelector('#viewGuardias.active #monthGrid [data-pick-day]', { timeout: 4000 });
  await ritmo.click('.dock-tab[data-view="viewDay"]');
  ok('Ritmo v2.2 abre con caches ritmo-v2.2, lee MG/Rol y pasa 50/50 pruebas', /Ritmo/.test(r.title) && r.cacheName === 'ritmo-v2.2' && r.self === '50/50' && /Repasar/.test(r.actsTxt), JSON.stringify(r));

  const allCalls = JSON.parse(await (await fetch(PUENTE + '/__calls')).text());
  const calls = allCalls.map((c) => c.esp.trim());
  ok('Urg, Geri y Anest llegan al puente con su especialidad', ['Urgencias', 'Geriatría', 'Anestesiología'].every((e) => calls.some((c) => c.startsWith(e.split(' ')[0]))), JSON.stringify(calls));
  ok('Urg manda una foto al puente (Vision IA) con su especialidad', allCalls.some((c) => c.img === true && c.esp.trim().startsWith('Urgencias')), JSON.stringify(allCalls));

  // Nadie escribe las claves viejas sin app
  const s = await ls(hub);
  const viejas = ['ra_v1_fichas', 'ra_v1_history', 'ra_v1_modules', 'ra_v1_patients', 'ra_v1_active_patient', 'ra_v1_px_list', 'ra_v1_px_active', 'ra_v1_hist', 'ra_v1_rol_guardias', 'ra_v1_ai_cfg', 'ra_v1_doc_profile'].filter((k) => k in s);
  const ritmoLegacy = Object.keys(await ls(ritmo)).filter((k) => k.startsWith('ritmo.') || k === 'ritmo-theme');
  ok('Ritmo no escribe sus claves viejas (ritmo.* / ritmo-theme) en este origen', ritmoLegacy.length === 0, ritmoLegacy.join(', '));
  ok('Ninguna app usa claves clínicas sin su prefijo', viejas.length === 0, viejas.join(', '));
  ok('Pacientes de MG intactos', /Juana Mg Uno/.test(s.ra_v1_mg_fichas || ''));
  ok('La cédula guardada en Anest llega a todas (ra_v1_med_cedula)', s.ra_v1_med_cedula === '1112223', s.ra_v1_med_cedula);

  await hub.reload(); await mg.reload(); await urg.reload(); await geri.reload(); await anest.reload(); await tyo.reload(); await ritmo.reload();
  for (const pSw of [hub, mg, urg, geri, anest, tyo, ritmo]) {
    await pSw.evaluate(() => Promise.race([navigator.serviceWorker && navigator.serviceWorker.ready, new Promise((r) => setTimeout(r, 6000))])).catch(() => {});
  }
  await hub.waitForTimeout(500);
  const keys = await hub.evaluate(() => caches.keys());
  ok('Cachés separados (Hub, MG, Urg, Geri, Anest, TyO, Ritmo)', ['resident-assist-hub-v0.48', 'mg-assist-v1.29', 'urg-assist-v1.31', 'geri-assist-v1.33', 'anest-assist-v1.35', 'tyo-assist-v88', 'ritmo-v2.2'].every((k) => keys.includes(k)), keys.join(', '));
  const tyoCoreCache = await hub.evaluate(async () => { try { return (await (await caches.open('tyo-assist-v88')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('TyO v81: la caché tyo-assist-v81 contiene RACore, Escriba 1.2, RAStudyLink 1.0 y láminas del Atlas HD', ['/core/ra-core-1.2.js', '/core/ra-scribe-1.2.js', '/core/ra-scribe-1.2.css', '/core/ra-study-link-1.0.js', '/core/ra-study-link-1.0.css', '/apps/tyo/atlas/garden-1.webp'].every((a) => tyoCoreCache.includes(a)), tyoCoreCache.length + ' entradas');
  const hubCieCache = await hub.evaluate(async () => { try { return (await (await caches.open('resident-assist-hub-v0.48')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Hub: la caché v0.48 contiene RAPlans, diagnostico, CIE-10, Ritmo, Metrics, RAE2EE, RAVaultIDB, RACloud, RASync, RAClinic, RADGIS, RAFhirR4, RANom151, RARagSearch y RARagCalc', ['/core/ra-plans-1.0.js', '/diagnostico/', '/core/ra-cie10-1.0.js', '/core/ra-ritmo-1.0.js', '/core/ra-metrics-1.0.js', '/core/ra-e2ee-1.0.js', '/core/ra-vault-idb-1.0.js', '/core/ra-cloud-1.0.js', '/core/ra-sync-1.0.js', '/core/ra-clinic-1.0.js', '/core/ra-dgis-1.0.js', '/core/ra-fhir-r4-1.0.js', '/core/ra-nom151-1.0.js', '/core/ra-rag-search-1.0.js', '/core/ra-rag-calc-1.0.js'].every((p) => hubCieCache.includes(p)), hubCieCache.join(', '));
  // ORL, Oftalmo y Radio v1.0: tarjetas del Hub, apertura sin errores de JS y claves propias con prefijo
  await irA(hub, 'apps');
  const nuevas = await hub.evaluate(() => document.body.innerText);
  ok('Hub muestra las tarjetas de ORL, Oftalmo, Radio, Derma y UCI', /Otorrinolaringolog/.test(nuevas) && /Oftalmolog/.test(nuevas) && /Radiolog/.test(nuevas) && /Dermatolog/.test(nuevas) && /UCI Assist/.test(nuevas));
  for (const [id, cache, titulo] of [['orl', 'orl-assist-v1.31', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.30', /Oftalmo Assist/], ['radio', 'radio-assist-v1.26', /Radio Assist/], ['derma', 'derma-assist-v1.23', /Derma Assist/], ['uci', 'uci-assist-v1.24', /UCI Assist/]]) {
    const n = await page('/apps/' + id + '/');
    const t = await n.evaluate(() => document.title);
    ok(id + ' v1.0 abre en apps/' + id + '/ (' + t + ')', titulo.test(t));
    const sw = await n.evaluate(async () => (await fetch('./sw.js')).text());
    ok(id + ' declara su propio CACHE_NAME ' + cache, sw.includes('"' + cache + '"'));
    const sucias = Object.keys(await ls(n)).filter((k) => /^ra_v1_(fichas|history|modules|active_ficha)$/.test(k));
    ok(id + ' no escribe claves clínicas sin su prefijo', sucias.length === 0, sucias.join(', '));
  }
  // Resident Study v0.7: tarjeta en Hub, 15 especialidades activas (120 temas: 20 en TyO con 10 en revisión, 12 en MI/Cx/GyO/Pedi u1–u3, 8 en Urg/Anest/MG), selector #btn-modulo/#sheet, caché study-v0.7 (144 recursos), offline y /core/** bloqueado
  ok('Hub muestra la tarjeta de Resident Study', /Resident Study/i.test(nuevas) && /Estudio y Certificaci/.test(nuevas));
  {
    const stPage = await page('/apps/study/');
    // El aviso «Nueva versión disponible» puede abrirse en cualquier momento (al terminar de actualizar el SW): se cierra con «Más tarde».
    await stPage.addLocatorHandler(stPage.locator('#sheet.open #sheet-actions button', { hasText: 'Más tarde' }), async (b) => { await b.click(); await stPage.waitForTimeout(250); });
    await stPage.waitForSelector('.hero-card, .topic, #sheet.open', { timeout: 6000 });
    await stPage.evaluate(() => navigator.serviceWorker && navigator.serviceWorker.ready).catch(() => {});
    await stPage.waitForTimeout(400);
    if (await stPage.locator('#sheet.open').count()) {
      await stPage.locator('#sheet-actions button, #sheet-x').first().click({ timeout: 2000 }).catch(() => {});
      await stPage.waitForTimeout(250);
    }
    await stPage.click('[data-tab="temario"]');
    await stPage.waitForSelector('#temario-list .topic', { timeout: 6000 });
    const stInfo = await stPage.evaluate(() => ({
      title: document.title,
      topics: document.querySelectorAll('#temario-list .topic').length,
      lessons: new Set(Array.from(document.querySelectorAll('#temario-list .atlas-grid .topic[data-slug]'), (t) => t.dataset.slug)).size,
      sucias: Object.keys(localStorage).filter((k) => /^ra_v1_(fichas|history|modules|active_ficha)$/.test(k))
    }));
    ok('Study v1.66 abre 20 temas de TyO y 140 lecciones R1–R4 sin claves clínicas', /Resident Study/.test(stInfo.title) && stInfo.topics === 160 && stInfo.lessons === 140 && stInfo.sucias.length === 0, JSON.stringify(stInfo));
    await stPage.click('#btn-modulo');
    await stPage.waitForSelector('#sheet.open #sheet-body [data-pick-mod]', { timeout: 4000 }).catch(async () => {
      await stPage.click('#btn-modulo');
      await stPage.waitForSelector('#sheet.open #sheet-body [data-pick-mod]', { timeout: 4000 });
    });
    const modSheet = await stPage.evaluate(() => ({
      vivos: document.querySelectorAll('#sheet-body [data-pick-mod]').length,
      pronto: document.querySelectorAll('#sheet-body .mod-opt:disabled').length
    }));
    ok('Study v0.7: selector de especialidad muestra 15 live y 0 próximamente', modSheet.vivos === 15 && modSheet.pronto === 0, JSON.stringify(modSheet));
    await stPage.click('#sheet-body [data-pick-mod="mi"]');
    await stPage.waitForFunction(() => document.getElementById('mod-chip').textContent === 'MI' && document.querySelector('#temario-list .topic'), null, { timeout: 15000 });
    await stPage.click('[data-tab="temario"]');
    await stPage.waitForSelector('#temario-list .topic', { timeout: 6000 });
    const miInfo = await stPage.evaluate(() => ({
      chip: (document.getElementById('mod-chip') || {}).textContent || '',
      units: document.querySelectorAll('#temario-list .unit-h').length,
      topics: document.querySelectorAll('#temario-list .topic').length,
      miLessons: document.querySelectorAll('#temario-list [data-slug^="mi-r"]').length
    }));
    ok('Study v1.66: cambia a MI (12 temas aprobados + 140 lecciones R1–R4 = 152) desde el selector modal', miInfo.chip === 'MI' && miInfo.units >= 3 && miInfo.topics === 152 && miInfo.miLessons === 140, JSON.stringify(miInfo));
    await stPage.click('#btn-modulo');
    await stPage.waitForSelector('#sheet.open', { timeout: 4000 });
    await stPage.click('#sheet-body [data-pick-mod="psiq"]');
    await stPage.waitForFunction(() => document.getElementById('mod-chip').textContent === 'Psiq' && document.querySelector('#temario-list .topic'), null, { timeout: 15000 });
    await stPage.click('[data-tab="temario"]');
    await stPage.waitForSelector('#temario-list .topic', { timeout: 6000 });
    const psiqInfo = await stPage.evaluate(() => ({
      chip: (document.getElementById('mod-chip') || {}).textContent || '',
      topics: document.querySelectorAll('#temario-list .topic').length
    }));
    ok('Study v0.7: cambia a Psiq (4 temas Nivel 2) desde el selector modal', psiqInfo.chip === 'Psiq' && psiqInfo.topics === 4, JSON.stringify(psiqInfo));
    await stPage.click('#btn-modulo');
    await stPage.waitForSelector('#sheet.open', { timeout: 4000 });
    await stPage.click('#sheet-body [data-pick-mod="tyo"]');
    await stPage.waitForFunction(() => document.getElementById('mod-chip').textContent === 'TyO' && document.querySelector('#temario-list .topic'), null, { timeout: 15000 });
    await stPage.click('.nav-btn[data-tab="plan"]');
    await stPage.waitForSelector('#tab-plan.active #btn-plan-sync', { timeout: 4000 });
    await stPage.click('#btn-plan-sync');
    await stPage.waitForTimeout(300);
    const stSynced = await stPage.evaluate(() => (JSON.parse(localStorage.getItem('ra_v1_ritmo_acts') || '[]')).some((a) => a.sourceApp === 'study' && /^\.\.\/study\//.test(a.sourceHref || '')));
    ok('Study v0.8: pestaña Plan sincroniza 14 días con Ritmo y enlace directo', stSynced);
    const stFoco = await stPage.evaluate(async () => {
      document.querySelector('.nav-btn[data-tab="inicio"]').click(); await new Promise((r) => setTimeout(r, 300));
      document.getElementById('btn-estudiar').click(); await new Promise((r) => setTimeout(r, 400));
      const r = { foco: document.body.classList.contains('ra-foco'), nav: getComputedStyle(document.querySelector('.bottom-nav')).display, sesion: !!localStorage.getItem('ra_v1_study_sesion'), x: !!document.querySelector('.tab-panel.active [data-ra-x]') };
      document.querySelector('.tab-panel.active [data-ra-x]').click(); await new Promise((r) => setTimeout(r, 300));
      document.querySelector('.nav-btn[data-tab="inicio"]').click(); await new Promise((r) => setTimeout(r, 300));
      r.vuelve = !document.body.classList.contains('ra-foco') && !!document.querySelector('[data-reanudar]');
      return r;
    });
    ok('Study v0.9: «Estudiar ahora» abre la pantalla enfocada (sin pestañas), guarda ra_v1_study_sesion y ofrece «Continuar»', stFoco.foco && stFoco.nav === 'none' && stFoco.sesion && stFoco.x && stFoco.vuelve, JSON.stringify(stFoco));
    await stPage.click('.nav-btn[data-tab="inicio"]');
    await stPage.reload(); await stPage.waitForTimeout(800);
    await stPage.evaluate(() => navigator.serviceWorker.ready);
    await stPage.waitForTimeout(400);
    await stPage.waitForFunction(() => document.documentElement.dataset.sinInternet === 'listo', null, { timeout: 300000 }).catch(() => {}); // lecciones por partes
    const stCache = await stPage.evaluate(async () => { try { return (await (await caches.open('study-v1.66')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('Study: caché study-v1.66 contiene el buscador RAG, corpus aprobado, 120 temas y 525 clases (TyO R1–R4 + MI R1–R4 + Cx R1–R4 + GyO R1–R3)', stCache.length === 2111 && ['/apps/study/lectura.css', '/apps/study/galeria/gyo-r3-b1.json', '/apps/study/galeria/gyo-r3-b7.json', '/apps/study/galeria/gyo-r3-b1-espectro-acrecion-placentaria.vtt', '/apps/study/galeria/gyo-r3-b6-hemorragia-masiva-refractaria.vtt', '/apps/study/galeria/gyo-r2-b1.json', '/apps/study/galeria/gyo-r2-b7.json', '/apps/study/galeria/gyo-r2-b1-preeclampsia-severa-hellp.vtt', '/apps/study/galeria/gyo-r2-b6-prolapso-organos-pelvicos-popq.vtt', '/apps/study/galeria/gyo-r1-b1.json', '/apps/study/galeria/gyo-r1-b7.json', '/apps/study/galeria/gyo-r1-b3-hpp-codigo-mater-r1.vtt', '/apps/study/galeria/gyo-r1-b5-biometria-fetal-basica.vtt', '/apps/study/galeria/cx-r4-b1.json', '/apps/study/galeria/cx-r4-b7.json', '/apps/study/galeria/cx-r4-b1-hipec-citorreduccion.vtt', '/apps/study/galeria/cx-r4-b3-trasplante-hepatico.vtt', '/apps/study/galeria/cx-r3-b1.json', '/apps/study/galeria/cx-r3-b7.json', '/apps/study/galeria/cx-r3-b1-cancer-esofago-ueg.vtt', '/apps/study/galeria/cx-r3-b6-trauma-vascular-retroperitoneal.vtt', '/apps/study/galeria/cx-r2-b1.json', '/apps/study/galeria/cx-r2-b7.json', '/apps/study/galeria/cx-r2-b1-erge-hernia-hiatal.vtt', '/apps/study/galeria/cx-r2-b6-cirugia-control-danos.vtt', '/apps/study/galeria/cx-r1-b1.json', '/apps/study/galeria/cx-r1-b7.json', '/apps/study/galeria/cx-r1-b3-patologia-biliar-benigna.vtt', '/apps/study/galeria/cx-r1-b5-atls-evaluacion-primaria.vtt', '/apps/study/galeria/mi-r4-b1.json', '/apps/study/galeria/mi-r4-b7.json', '/apps/study/galeria/mi-r4-nb3-b1-cpc-razonamiento-experto.png', '/apps/study/galeria/mi-r4-b7-certificacion-cmmi-dpc.vtt', '/apps/study/galeria/mi-r3-b1.json', '/apps/study/galeria/mi-r3-b7.json', '/apps/study/galeria/mi-r3-nb3-b1-choque-hemodinamica.png', '/apps/study/galeria/mi-r3-b7-pocus-avanzado-vexus.vtt', '/apps/study/galeria/mi-r2-b1.json', '/apps/study/galeria/mi-r2-b7.json', '/apps/study/galeria/mi-r2-nb3-b1-valvulopatias.png', '/apps/study/galeria/mi-r2-b7-metodologia-investigacion.vtt', '/apps/study/galeria/mi-r1-b1.json', '/apps/study/galeria/mi-r1-b7.json', '/apps/study/galeria/mi-r1-nb3-b2-coronario.png', '/apps/study/galeria/mi-r1-b7-evc-isquemico-hemorragico.vtt', '/apps/study/galeria/tyo-r4-b7.json', '/apps/study/galeria/r4-lid-certificacion-bienestar.vtt', '/apps/study/galeria/tyo-r4-b1.json', '/apps/study/galeria/r4-adv-nb3-pso.png', '/apps/study/galeria/tyo-r3-b7.json', '/apps/study/galeria/r3-pel-anillo-urgencia.vtt', '/apps/study/galeria/tyo-r3-b1.json', '/apps/study/galeria/r3-pel-nb3-anillo.png', '/apps/study/galeria/tyo-r2-b7.json', '/apps/study/galeria/r2-col-metodologia-tesis.vtt', '/apps/study/galeria/tyo-r2-b1.json', '/apps/study/galeria/r2-sup-nb3-hombro-placa.png', '/apps/study/galeria/tyo-r1-b7.json', '/apps/study/galeria/bioetica-consentimiento-mbe.vtt', '/apps/study/galeria/tyo-r1-b5.json', '/apps/study/galeria/superior-radio-distal.vtt', '/apps/study/galeria/tyo-r1-b4.json', '/apps/study/galeria/trauma-politrauma.vtt', '/apps/study/galeria/ao-traccion.vtt', '/apps/study/galeria/tyo-r1-b3.json', '/apps/study/galeria/tyo.json', '/apps/study/galeria/bases-consolidacion.vtt', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-rag-search-1.0.js', '/herramientas/rag/corpus-study-approved-v1.json', '/apps/study/contenido/modulos.json', '/apps/study/contenido/tyo/temario.json', '/apps/study/contenido/mi/temario.json', '/apps/study/contenido/mi/tromboembolia-pulmonar-aguda.json', '/apps/study/contenido/cx/diverticulitis-aguda-complicada.json', '/apps/study/contenido/gyo/diabetes-gestacional-control-obstetrico.json', '/apps/study/contenido/pedi/enfermedad-kawasaki-pediatrica.json', '/apps/study/contenido/psiq/temario.json', '/apps/study/contenido/radio/temario.json'].every((p) => stCache.includes(p)), stCache.length + ' entradas');
    await ctx.setOffline(true);
    let stOff = 'sin datos';
    try { await stPage.reload(); await stPage.waitForTimeout(700); stOff = await stPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { stOff = 'error: ' + x.message; }
    await stPage.click('.nav-btn[data-tab="temario"]');
    await stPage.fill('#temario-q', 'crisis asmatica pediatrica');
    await stPage.waitForFunction(() => { const item = document.querySelector('#evidence-results .evidence-result'); return item && /Crisis asmática pediátrica/i.test(item.textContent) && /Abrir tema completo/.test(item.textContent); }, null, { timeout: 10000 }).catch(() => {});
    const stRagOffline = await stPage.evaluate(() => ({ version: window.RARagSearch && window.RARagSearch.VERSION, status: document.getElementById('evidence-status').textContent, item: document.querySelector('#evidence-results .evidence-result')?.textContent || '', corpusRequests: performance.getEntriesByType('resource').filter((x) => new URL(x.name).pathname === '/herramientas/rag/corpus-study-approved-v1.json').length, remoteRequests: performance.getEntriesByType('resource').filter((x) => new URL(x.name).origin !== location.origin).length }));
    ok('Study offline: búsqueda local encuentra evidencia pediátrica con cita y enlace al tema', stRagOffline.version === '1.0.1' && /coincidencia/i.test(stRagOffline.status) && /Crisis asmática pediátrica/i.test(stRagOffline.item) && /2026-12-09/.test(stRagOffline.item) && stRagOffline.corpusRequests > 0 && stRagOffline.remoteRequests === 0, JSON.stringify(stRagOffline));
    await ctx.setOffline(false);
    ok('Study sin red: recarga con window.RACore definido', /^object 1\./.test(stOff) && /Resident Study/.test(stOff), stOff);
    const ctxStBlk = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pStBlk = await ctxStBlk.newPage();
    pStBlk.on('pageerror', (x) => errs.push('study-sin-nucleo: ' + x.message));
    await pStBlk.route('**/core/**', (q) => q.abort());
    await pStBlk.goto(BASE + '/apps/study/'); await pStBlk.waitForTimeout(600);
    const stNoCore = await pStBlk.evaluate(() => typeof window.RACore === 'undefined' && /Resident Study/.test(document.title));
    ok('Study con /core/** bloqueado: abre sin RACore ni errores de JS', stNoCore);
    await ctxStBlk.close();
  }
  // ENARM Assist v1.26, banco, autodiagnóstico y práctica sin conexión.
  ok('Hub muestra la tarjeta de ENARM Assist', /ENARM Assist/i.test(nuevas) && /Preparación ENARM/i.test(nuevas));
  {
    const enPage = await page('/apps/enarm/');
    await enPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const enInfo = await enPage.evaluate(() => ({ title: document.title }));
    ok('ENARM abre en apps/enarm/', /ENARM Assist/.test(enInfo.title), JSON.stringify(enInfo));
    const enSelf = await enPage.evaluate(async () => { try { const r = await window.ENARM_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    await enPage.evaluate(() => { const sx = document.getElementById('sheet-x'); const s = document.getElementById('sheet'); if (s && s.classList.contains('open') && sx) sx.click(); });
    await enPage.click('.nav-btn[data-tab="casos"]');
    await enPage.waitForSelector('#f-dif [data-fd]', { timeout: 4000 });
    const enDifCount = await enPage.evaluate(() => document.querySelectorAll('#f-dif [data-fd]').length);
    const enVolCount = await enPage.evaluate(() => document.querySelectorAll('#f-vol [data-fv]').length);
    const enHasQ = await enPage.evaluate(() => !!document.getElementById('f-q'));
    ok('ENARM v1.26: autodiagnóstico 86/86 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '87/87' && enDifCount === 4 && enVolCount === 13 && enHasQ, JSON.stringify({ enSelf, enDifCount, enVolCount, enHasQ }));
    const enFoco = await enPage.evaluate(async () => {
      document.querySelector('.nav-btn[data-tab="hoy"]').click(); await new Promise((r) => setTimeout(r, 300));
      document.getElementById('btn-estudiar').click(); await new Promise((r) => setTimeout(r, 400));
      const r = { foco: document.body.classList.contains('ra-foco'), nav: getComputedStyle(document.querySelector('.bottom-nav')).display, sesion: !!localStorage.getItem('ra_v1_enarm_sesion'), x: !!document.querySelector('.tab-panel.active [data-ra-x]') };
      document.querySelector('.tab-panel.active [data-ra-x]').click(); await new Promise((r) => setTimeout(r, 300));
      document.querySelector('.nav-btn[data-tab="hoy"]').click(); await new Promise((r) => setTimeout(r, 300));
      r.vuelve = !document.body.classList.contains('ra-foco') && !!document.querySelector('[data-continuar]');
      return r;
    });
    ok('ENARM v1.4: «Estudiar ahora» abre la pantalla enfocada (sin pestañas), guarda ra_v1_enarm_sesion y ofrece «Continuar»', enFoco.foco && enFoco.nav === 'none' && enFoco.sesion && enFoco.x && enFoco.vuelve, JSON.stringify(enFoco));
    await enPage.evaluate(() => { const sx = document.getElementById('sheet-x'); const s = document.getElementById('sheet'); if (s && s.classList.contains('open') && sx) sx.click(); });
    await enPage.click('.nav-btn[data-tab="plan"]');
    await enPage.waitForSelector('#tab-plan.active #btn-en-sync', { timeout: 4000 });
    await enPage.click('#btn-en-sync');
    await enPage.waitForTimeout(250);
    await enPage.reload(); await enPage.waitForTimeout(800);
    await enPage.evaluate(() => navigator.serviceWorker.ready);
    await enPage.waitForTimeout(600);
    const enCache = await enPage.evaluate(async () => { try { return (await (await caches.open('enarm-v1.26')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    const indiceEnarm = require('../apps/enarm/data/manifest-index.json');
    const datosEnarm = ['manifest-index.json', ...indiceEnarm.bancos.map(b => b.archivo)].map(f => '/apps/enarm/data/' + f);
    const nucleoEnarm = ['/apps/enarm/', '/apps/enarm/enarm-schema-1.1.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css'];
    ok('ENARM v1.26: caché con núcleo, índice y todos los bancos de casos y perlas',
      [...nucleoEnarm, ...datosEnarm].every(x => enCache.includes(x) || enCache.includes(x + 'index.html')), enCache.join(', '));
    await ctx.setOffline(true);
    let enOff = 'sin datos';
    try { await enPage.reload(); await enPage.waitForTimeout(800); enOff = await enPage.evaluate(() => document.title); } catch (x) { enOff = 'error: ' + x.message; }
    await enPage.click('.nav-btn[data-tab="casos"]');
    await enPage.click('#f-vol [data-fv="vol11"]');
    const volumen11 = await enPage.textContent('#casos-body [data-practicar]');
    await enPage.fill('#f-q', 'silice');
    await enPage.click('[data-caso="enarm_volonce_c076"]');
    await enPage.click('#run-body [data-eop="0"]');
    const revision11 = await enPage.evaluate(() => ({
      estado: document.querySelector('#run-body .vineta')?.textContent.includes('En revisión'),
      descartes: document.querySelectorAll('#run-body .fb li').length,
      guia: !!document.querySelector('#run-body .fb a[href^="https://www.imss.gob.mx/"]')
    }));
    await enPage.click('#run-body [data-esig]');
    ok('Volumen 11 sin red: busca sin acento, muestra fuente y descartes y avanza en el caso',
      /80 casos.*160 reactivos/.test(volumen11) && revision11.estado && revision11.descartes === 3 && revision11.guia &&
      /Pregunta 2 de 2/.test(await enPage.textContent('#run-body .q-meta')), JSON.stringify(revision11));
    await enPage.click('#run-body [data-salir]');
    await enPage.click('.nav-btn[data-tab="casos"]');
    await enPage.fill('#f-q', '');
    await enPage.click('#f-vol [data-fv="vol6"]');
    const volumen = await enPage.textContent('#casos-body [data-practicar]');
    await enPage.fill('#f-q', 'colestasis');
    await enPage.click('[data-caso="enarm_volseis_c017"]');
    await enPage.click('#run-body [data-eop="0"]');
    const revision = await enPage.evaluate(() => ({
      estado: document.querySelector('#run-body .vineta')?.textContent.includes('En revisión'),
      descartes: document.querySelectorAll('#run-body .fb li').length,
      guia: document.querySelector('#run-body .fb a[href^="https://publications.smfm.org/"]')?.hostname
    }));
    ok('ENARM permite filtrar y resolver el volumen 6 sin red con explicaciones y referencias',
      /32 casos.*96 reactivos/.test(volumen) && revision.estado && revision.descartes === 3 && revision.guia === 'publications.smfm.org', JSON.stringify(revision));
    await ctx.setOffline(false);
    ok('ENARM sin red: recarga desde la caché', /ENARM Assist/.test(enOff), enOff);
    const enSucias = await enPage.evaluate(() => Object.keys(localStorage).filter((k) => /enarm/.test(k) && !k.startsWith('ra_v1_enarm_')));
    ok('ENARM no escribe claves fuera de ra_v1_enarm_*', enSucias.length === 0, enSucias.join(', '));
  }
  // MIR Assist v1.10, tarjeta en Hub, autodiagnóstico y caché mir-v1.10 (index, esquema, núcleo y bancos), sin red y solo ra_v1_mir_*
  ok('Hub muestra la tarjeta de MIR Assist', /MIR Assist/i.test(nuevas) && /Preparación MIR/i.test(nuevas));
  {
    const mirPage = await page('/apps/mir/');
    await mirPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const mirInfo = await mirPage.evaluate(() => ({ title: document.title }));
    ok('MIR v1.10 abre en apps/mir/', /MIR Assist/.test(mirInfo.title), JSON.stringify(mirInfo));
    const mirSelf = await mirPage.evaluate(async () => { try { const r = await window.MIR_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('MIR v1.10 · autodiagnóstico 82/82 + integridad', mirSelf === '83/83', String(mirSelf));
    await mirPage.reload(); await mirPage.waitForTimeout(800);
    await mirPage.evaluate(() => navigator.serviceWorker.ready);
    await mirPage.waitForTimeout(600);
    const mirCache = await mirPage.evaluate(async () => { try { return (await (await caches.open('mir-v1.10')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('MIR: caché mir-v1.10 con index, esquema, núcleo, ra-ds (escritorio) y bancos', ['/apps/mir/', '/apps/mir/mir-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ds-1.0.css', '/apps/mir/data/manifest-index.json', '/apps/mir/data/med.json', '/apps/mir/data/ritmos.json', '/apps/mir/data/analitica.json', '/apps/mir/data/consultas.json', '/apps/mir/data/exploracion.json', '/apps/mir/data/guardiamedica.json', '/apps/mir/data/bases.json', '/apps/mir/data/cirugia.json', '/apps/mir/data/sentidos.json', '/apps/mir/data/crecimiento.json', '/apps/mir/data/reproductiva.json', '/apps/mir/data/conducta.json', '/apps/mir/data/metodos.json', '/apps/mir/data/cardiopulmonar.json', '/apps/mir/data/digestivometabolico.json', '/apps/mir/data/sistemicas.json', '/apps/mir/data/clinicamedica.json', '/apps/mir/data/quirurgicas.json', '/apps/mir/data/especialidades.json', '/apps/mir/data/infancia.json', '/apps/mir/data/mujer.json', '/apps/mir/data/saludmental.json', '/apps/mir/data/epidemiologia.json', '/apps/mir/data/saludpublica.json', '/apps/mir/data/perlas-es.json'].every((x) => mirCache.includes(x) || mirCache.includes(x + 'index.html')), mirCache.join(', '));
    await ctx.setOffline(true);
    let mirOff = 'sin datos';
    try { await mirPage.reload(); await mirPage.waitForTimeout(800); mirOff = await mirPage.evaluate(() => document.title); } catch (x) { mirOff = 'error: ' + x.message; }
    await mirPage.click('.nav-btn[data-tab="casos"]');
    const mirTodo = await mirPage.textContent('#casos-body [data-practicar]');
    ok('MIR sin red carga 420 casos en 30 asignaturas', /420 casos.*421 preguntas/.test(mirTodo) &&
      await mirPage.locator('#f-asignatura option').count() === 31, mirTodo);
    await mirPage.selectOption('#f-asignatura', 'genetica');
    const mirGen = await mirPage.textContent('#casos-body [data-practicar]');
    await mirPage.click('[data-caso="mir_clinicamedica_c020"]');
    await mirPage.click('#run-body [data-eop="0"]');
    const mirFicha = await mirPage.evaluate(() => document.querySelectorAll('#run-body .fb li').length === 3 &&
      !!document.querySelector('#run-body .fb a[href^="https://www.msdmanuals.com/"]'));
    ok('MIR filtra y explica los casos de genética sin conexión', /7 casos.*7 preguntas/.test(mirGen) && mirFicha, mirGen);
    await ctx.setOffline(false);
    ok('MIR sin red: recarga desde la caché', /MIR Assist/.test(mirOff), mirOff);
    const mirSucias = await mirPage.evaluate(() => Object.keys(localStorage).filter((k) => /(^|_)mir_/.test(k) && !k.startsWith('ra_v1_mir_')));
    ok('MIR no escribe claves fuera de ra_v1_mir_*', mirSucias.length === 0, mirSucias.join(', '));
  }
  // USMLE Assist v1.14, tarjeta en Hub, autodiagnóstico y caché de ambos pasos, sin red y solo ra_v1_usmle_*
  ok('Hub muestra la tarjeta de USMLE Assist', /USMLE Assist/i.test(nuevas) && /Preparación USMLE/i.test(nuevas));
  {
    const usPage = await page('/apps/usmle/');
    await usPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const usInfo = await usPage.evaluate(() => ({ title: document.title }));
    ok('USMLE v1.0 abre en apps/usmle/', /USMLE Assist/.test(usInfo.title), JSON.stringify(usInfo));
    await usPage.addLocatorHandler(usPage.locator('#sheet.open #sheet-x'), async (b) => { await b.click(); await usPage.waitForTimeout(200); });
    const usSelf = await usPage.evaluate(async () => { try { const r = await window.USMLE_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('USMLE v1.14 · autodiagnóstico 85/85 + integridad', usSelf === '86/86', String(usSelf));
    await usPage.evaluate(() => { const sx = document.getElementById('sheet-x'); const s = document.getElementById('sheet'); if (s && s.classList.contains('open') && sx) sx.click(); });
    await usPage.click('#tab-hoy [data-set-step="1"]');
    await usPage.waitForTimeout(200);
    await usPage.click('.nav-btn[data-tab="sim"]');
    await usPage.waitForSelector('#tab-sim.active [data-modo="s1_completo"]', { timeout: 4000 });
    const s1SimOk = await usPage.evaluate(() => ['s1_bloque', 's1_medio', 's1_a', 's1_b'].every(m => document.querySelector('[data-modo="' + m + '"]')) && !!document.querySelector('[data-modo="s1_completo"]') && /Step 1/.test(document.getElementById('sim-body').textContent));
    ok('USMLE v1.4: selector Step 1 activa simulacros oficiales (14 bloques / 280 q Pass/Fail)', s1SimOk);
    await usPage.click('.nav-btn[data-tab="casos"]');
    await usPage.waitForSelector('#tab-casos.active [data-caso^="usmle_stepone_"]', { timeout: 4000 });
    const s1CasosCount = await usPage.evaluate(() => document.querySelectorAll('#casos-body .topic[data-caso^="usmle_step"]').length);
    ok('USMLE v1.9: Casos Step 1 carga las 296 viñetas de ciencias básicas', s1CasosCount === 296, String(s1CasosCount));
    await usPage.click('#tab-casos [data-set-step="2ck"]');
    const ckPractica = await usPage.textContent('#casos-body [data-practicar]');
    ok('Step 2 CK carga los 175 casos y 316 preguntas', /175 casos.*316 preguntas/.test(ckPractica), ckPractica);
    await usPage.click('.nav-btn[data-tab="hoy"]');
    const usFoco = await usPage.evaluate(async () => {
      document.querySelector('.nav-btn[data-tab="hoy"]').click(); await new Promise((r) => setTimeout(r, 300));
      document.getElementById('btn-estudiar').click(); await new Promise((r) => setTimeout(r, 400));
      const r = { foco: document.body.classList.contains('ra-foco'), nav: getComputedStyle(document.querySelector('.bottom-nav')).display, sesion: !!localStorage.getItem('ra_v1_usmle_sesion'), x: !!document.querySelector('.tab-panel.active [data-ra-x]') };
      document.querySelector('.tab-panel.active [data-ra-x]').click(); await new Promise((r) => setTimeout(r, 300));
      document.querySelector('.nav-btn[data-tab="hoy"]').click(); await new Promise((r) => setTimeout(r, 300));
      r.vuelve = !document.body.classList.contains('ra-foco') && !!document.querySelector('[data-continuar]');
      return r;
    });
    ok('USMLE v1.2: «Estudiar ahora» abre la pantalla enfocada (sin pestañas), guarda ra_v1_usmle_sesion y ofrece «Continuar»', usFoco.foco && usFoco.nav === 'none' && usFoco.sesion && usFoco.x && usFoco.vuelve, JSON.stringify(usFoco));
    await usPage.evaluate(() => { const sx = document.getElementById('sheet-x'); const s = document.getElementById('sheet'); if (s && s.classList.contains('open') && sx) sx.click(); });
    await usPage.click('.nav-btn[data-tab="plan"]');
    await usPage.waitForSelector('#tab-plan.active #btn-us-sync', { timeout: 4000 });
    await usPage.click('#btn-us-sync');
    await usPage.waitForTimeout(250);
    await usPage.reload(); await usPage.waitForTimeout(800);
    await usPage.evaluate(() => navigator.serviceWorker.ready);
    await usPage.waitForTimeout(600);
    const usCache = await usPage.evaluate(async () => { try { return (await (await caches.open('usmle-v1.14')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('USMLE: caché usmle-v1.14 con index, esquema, núcleo, ra-ritmo, ra-ds (escritorio), step1.json y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css', '/apps/usmle/data/manifest-index.json', '/apps/usmle/data/med.json', '/apps/usmle/data/ckacute.json', '/apps/usmle/data/ckmedicine.json', '/apps/usmle/data/ckclinic.json', '/apps/usmle/data/ckpediatrics.json', '/apps/usmle/data/ckobstetrics.json', '/apps/usmle/data/ckpsychiatry.json', '/apps/usmle/data/cksurgery.json', '/apps/usmle/data/step1.json', '/apps/usmle/data/stepcardio.json', '/apps/usmle/data/stepvisceral.json', '/apps/usmle/data/stepdefense.json', '/apps/usmle/data/stepneuro.json', '/apps/usmle/data/stephormones.json', '/apps/usmle/data/stepfoundations.json', '/apps/usmle/data/stepvascular.json', '/apps/usmle/data/stepdigestion.json', '/apps/usmle/data/stepimmunity.json', '/apps/usmle/data/stepbrain.json', '/apps/usmle/data/stepstructure.json', '/apps/usmle/data/stepgrowth.json', '/apps/usmle/data/stepcommunity.json', '/apps/usmle/data/perlas-us.json'].every((x) => usCache.includes(x) || usCache.includes(x + 'index.html')), usCache.join(', '));
    await ctx.setOffline(true);
    let usOff = 'sin datos';
    try { await usPage.reload(); await usPage.waitForTimeout(800); usOff = await usPage.evaluate(() => document.title); } catch (x) { usOff = 'error: ' + x.message; }
    await usPage.click('.nav-btn[data-tab="casos"]');
    await usPage.click('#tab-casos [data-set-step="2ck"]');
    await usPage.click('#f-troncal [data-ft="peds"]');
    const ckPediatria = await usPage.textContent('#casos-body [data-practicar]');
    ok('Step 2 CK filtra pediatría sin conexión', /33 casos.*60 preguntas/.test(ckPediatria) &&
      await usPage.locator('#casos-body [data-caso^="usmle_ckpediatrics_"]').count() === 26, ckPediatria);
    await usPage.click('#tab-casos [data-set-step="1"]');
    await usPage.click('#f-troncal [data-fsis="pregnancy"]');
    const usPreg = await usPage.textContent('#casos-body [data-practicar]');
    await usPage.click('[data-caso="usmle_stepgrowth_c015"]');
    await usPage.click('#run-body [data-eop="0"]');
    const usFeedback = await usPage.evaluate(() => document.querySelectorAll('#run-body .fb li').length === 3 &&
      !!document.querySelector('#run-body .fb a[href^="https://www.ncbi.nlm.nih.gov/"]'));
    ok('Step 1 permite filtrar y resolver las preguntas de embarazo sin conexión', /9 casos.*18 preguntas/.test(usPreg) && usFeedback, usPreg);
    await ctx.setOffline(false);
    ok('USMLE sin red: recarga desde la caché', /USMLE Assist/.test(usOff), usOff);
    const usSucias = await usPage.evaluate(() => Object.keys(localStorage).filter((k) => /usmle/.test(k) && !k.startsWith('ra_v1_usmle_')));
    ok('USMLE no escribe claves fuera de ra_v1_usmle_*', usSucias.length === 0, usSucias.join(', '));
  }
  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)
  const mgCore = await hub.evaluate(async () => { try { return (await (await caches.open('mg-assist-v1.29')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('MG: la caché de MG contiene /core/ra-core-1.2.js, ra-cie10, el Escriba (ra-scribe-1.2 .js y .css), RAStudyLink 1.0, la barra guiada (ra-pasos-1.0 .js y .css), plantillas.js y catalogo.js', ['/core/ra-core-1.2.js', '/core/ra-pasos-1.0.js', '/core/ra-pasos-1.0.css', '/core/ra-cie10-1.0.js', '/core/ra-scribe-1.2.js', '/core/ra-scribe-1.2.css', '/core/ra-study-link-1.0.js', '/core/ra-study-link-1.0.css', '/apps/receta/plantillas.js', '/apps/receta/catalogo.js'].every((p) => mgCore.includes(p)), mgCore.join(', '));
  await ctx.setOffline(true);
  let mgOff = 'sin datos';
  try { await mg.reload(); await mg.waitForTimeout(800); mgOff = await mg.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + (window.RECETA_PLANTILLAS_PED && window.RECETA_PLANTILLAS_PED.length) + ' ' + document.title); } catch (x) { mgOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('MG sin red: recarga con RACore 1.2 y 222 plantillas (194 adulto + 28 pediatría)', /^object 1\..* 194 28 MG Assist/.test(mgOff), mgOff);
  const ctxB = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  const pb = await ctxB.newPage(); const postsB = [];
  pb.on('pageerror', (x) => errs.push('mg-sin-nucleo: ' + x.message));
  pb.on('request', (q) => { if (q.method() === 'POST') postsB.push(q.url()); });
  await pb.route('**/core/**', (q) => q.abort());
  await pb.addInitScript(([u, t]) => { localStorage.setItem('ra_v1_conn_mode', 'proxy'); localStorage.setItem('ra_v1_proxy_url', u); localStorage.setItem('ra_v1_proxy_token', t); }, [PUENTE, TOKEN]);
  await pb.goto(BASE + '/apps/mg/'); await pb.waitForTimeout(800);
  ok('MG con /core/** bloqueado: abre sin RACore', (await pb.evaluate(() => typeof window.RACore)) === 'undefined');
  await pb.fill('#ren-edad', '40'); await pb.selectOption('#ren-sexo', 'M'); await pb.fill('#ren-peso', '70'); await pb.fill('#ren-talla', '170'); await pb.fill('#ren-cr', '0.9');
  await pb.waitForTimeout(300);
  const cg = await pb.evaluate(() => document.getElementById('ren-cg-val').textContent);
  ok('MG sin núcleo: la calculadora renal funciona (Cockcroft-Gault ~108)', /10[78]/.test(cg), cg);
  await pb.evaluate(() => { const t = document.getElementById('nota-input'); t.value = 'Paciente masculino con dolor torácico 4431234567'; t.dispatchEvent(new Event('input', { bubbles: true })); });
  const piiTxt = await pb.evaluate(() => document.getElementById('nota-pii-status').textContent);
  ok('MG sin núcleo: el indicador de datos personales dice «No se pudo verificar» (no «Sin datos personales»)', /No se pudo verificar/.test(piiTxt) && !/Sin datos personales/.test(piiTxt), piiTxt);
  await pb.evaluate(() => document.getElementById('btn-format-ai').click()); await pb.waitForTimeout(700);
  const toastB = await pb.evaluate(() => document.getElementById('toast').textContent);
  ok('MG sin núcleo: la IA avisa «Recarga con internet» y no envía nada al puente', /Recarga con internet/.test(toastB) && postsB.filter((u) => u.startsWith(PUENTE)).length === 0, toastB + ' | POST: ' + postsB.join(','));
  await pb.evaluate(() => { document.getElementById('bk-pass').value = 'clave-prueba-123'; document.getElementById('bk-pass2').value = 'clave-prueba-123'; document.getElementById('btn-bk-crear').click(); }); await pb.waitForTimeout(500);
  ok('MG sin núcleo: el respaldo avisa «Recarga con internet»', /Recarga con internet/.test(await pb.evaluate(() => document.getElementById('toast').textContent)));
  ok('MG sin núcleo: ningún POST salió al puente', postsB.filter((u) => u.startsWith(PUENTE)).length === 0, postsB.join(','));
  await ctxB.close();
  // Fase 4b: las 7 apps restantes de Plantilla A cargan RACore 1.0, lo cachean en sw.js y abren sin red ni errores con /core/** bloqueado
  const extraA = [
    ['cx', 'cx-assist-v1.36', /Cx Assist/, '1.2'],
    ['gyo', 'gyo-assist-v1.36', /GyO Assist/, '1.2'],
    ['mi', 'mi-assist-v1.36', /MI Assist/, '1.2'],
    ['pedi', 'pedi-assist-v1.40', /Pedi Assist/, '1.2'],
    ['orl', 'orl-assist-v1.31', /ORL Assist/, '1.2'],
    ['oftalmo', 'oftalmo-assist-v1.30', /Oftalmo Assist/, '1.2'],
    ['radio', 'radio-assist-v1.26', /Radio Assist/, '1.2'],
    ['derma', 'derma-assist-v1.23', /Derma Assist/, '1.2'],
    ['uci', 'uci-assist-v1.24', /UCI Assist/, '1.2']
  ];
  const pagesA = {};
  for (const [id, cache, tit, sv] of extraA) {
    pagesA[id] = await page('/apps/' + id + '/');
    await pagesA[id].waitForTimeout(400);
    await pagesA[id].reload();
    await pagesA[id].waitForTimeout(500);
    const hasCoreCache = await hub.evaluate(async ([cn, v]) => {
      try {
        const paths = (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname);
        return ['/core/ra-core-1.2.js', '/core/ra-scribe-' + v + '.js', '/core/ra-scribe-' + v + '.css'].every((a) => paths.includes(a));
      } catch (_) { return false; }
    }, [cache, sv]);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.2.js y el Escriba (ra-scribe-' + sv + ' .js y .css)', hasCoreCache);
  }
  await ctx.setOffline(true);
  for (const [id, , tit] of extraA) {
    let st = 'sin datos';
    try { await pagesA[id].reload(); await pagesA[id].waitForTimeout(600); st = await pagesA[id].evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { st = 'error: ' + x.message; }
    ok(id + ' sin red: recarga con window.RACore definido', /^object 1\./.test(st) && tit.test(st), st);
  }
  await ctx.setOffline(false);
  const ctxB4b = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  for (const [id, , tit] of extraA) {
    const p4 = await ctxB4b.newPage();
    p4.on('pageerror', (x) => errs.push(id + '-sin-nucleo: ' + x.message));
    await p4.route('**/core/**', (q) => q.abort());
    await p4.goto(BASE + '/apps/' + id + '/'); await p4.waitForTimeout(600);
    const sinRac = await p4.evaluate((reSrc) => typeof window.RACore === 'undefined' && new RegExp(reSrc).test(document.title), tit.source);
    ok(id + ' con /core/** bloqueado: abre sin RACore ni errores de JS', sinRac);
    await p4.close();
  }
  await ctxB4b.close();
  // Fase 6b: Psiq, Urg, Geri y Anest (caché de ra-core-1.2.js, offline, bloqueo /core/** y falla atómica de sw.js sin núcleo)
  const fase5 = [
    ['psiq', 'psiq-assist-v1.32', /Psiq Assist/],
    ['urg', 'urg-assist-v1.31', /Urg Assist/],
    ['geri', 'geri-assist-v1.33', /Geri Assist/],
    ['anest', 'anest-assist-v1.35', /Anest Assist/]
  ];
  const psiqPage = await page('/apps/psiq/');
  await psiqPage.waitForTimeout(400);
  await psiqPage.reload();
  const pages5 = { psiq: psiqPage, urg, geri, anest };
  for (const [id] of fase5) {
    await pages5[id].evaluate(() => Promise.race([navigator.serviceWorker && navigator.serviceWorker.ready, new Promise((r) => setTimeout(r, 8000))])).catch(() => {});
  }
  await psiqPage.waitForTimeout(300);
  for (const [id, cache] of fase5) {
    const hasCore5 = await hub.evaluate(async (cn) => {
      try {
        const paths = (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname);
        return ['/core/ra-core-1.2.js', '/core/ra-scribe-1.2.js', '/core/ra-scribe-1.2.css'].every((a) => paths.includes(a));
      } catch (_) { return false; }
    }, cache);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.2.js y el Escriba (ra-scribe-1.2 .js y .css)', hasCore5);
  }
  await ctx.setOffline(true);
  for (const [id, , tit] of fase5) {
    let st = 'sin datos';
    try { await pages5[id].reload(); await pages5[id].waitForTimeout(600); st = await pages5[id].evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { st = 'error: ' + x.message; }
    ok(id + ' sin red: recarga con window.RACore definido', /^object 1\./.test(st) && tit.test(st), st);
  }
  await ctx.setOffline(false);
  const ctxB5 = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  for (const [id, , tit] of fase5) {
    const p5 = await ctxB5.newPage();
    p5.on('pageerror', (x) => errs.push(id + '-sin-nucleo: ' + x.message));
    await p5.route('**/core/**', (q) => q.abort());
    await p5.goto(BASE + '/apps/' + id + '/'); await p5.waitForTimeout(600);
    const sinRac = await p5.evaluate((reSrc) => typeof window.RACore === 'undefined' && new RegExp(reSrc).test(document.title), tit.source);
    ok(id + ' con /core/** bloqueado: abre sin RACore ni errores de JS', sinRac);
    await p5.close();
  }
  await ctxB5.close();
  // Atomicidad de install en los 4 sw.js: si /core/** falla al instalar, la caché no queda instalada sin el núcleo
  const ctxSwFail = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxSwFail.route('**/core/**', (q) => q.abort());
  for (const [id, cache] of fase5) {
    const pSw = await ctxSwFail.newPage();
    await pSw.goto(BASE + '/apps/' + id + '/');
    await pSw.waitForTimeout(1200);
    const swAtomicOk = await pSw.evaluate(async (cn) => {
      try {
        const reg = await navigator.serviceWorker.getRegistration();
        const hasCache = (await caches.keys()).includes(cn);
        const cacheKeys = hasCache ? (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname) : [];
        const badInstalled = Boolean(reg && (reg.active || reg.waiting)) && !cacheKeys.includes('/core/ra-core-1.2.js');
        return !badInstalled && !hasCache;
      } catch (_) { return false; }
    }, cache);
    ok(id + ': sw.js falla atómicamente en install si falta /core/ra-core-1.2.js', swAtomicOk);
    await pSw.close();
  }
  await ctxSwFail.close();

  // Recetario v1.5: abre, lee perfil compartido, bóveda cifrada + firma + logo sin claro, 0 llamadas al puente, caché y offline
  const callsBeforeReceta = JSON.parse(await (await fetch(PUENTE + '/__calls')).text()).length;
  const recPage = await page('/apps/receta/');
  await recPage.waitForTimeout(500);
  const recMeta = await recPage.evaluate(() => ({ title: document.title, catLen: window.RECETA_CATALOGO && window.RECETA_CATALOGO.length, nom: document.getElementById('m-nombre').value, ced: document.getElementById('m-cedula').value }));
  ok('Recetario v1.5 abre con 403 genéricos y lee perfil del Hub', /Recetario/.test(recMeta.title) && recMeta.catLen === 403 && recMeta.nom === 'Dr. Prueba Hub' && recMeta.ced === '1112223', JSON.stringify(recMeta));
  await recPage.fill('#v-create-pin', '482913');
  await recPage.fill('#v-create-pin2', '482913');
  await recPage.click('#btn-vault-create');
  await recPage.waitForSelector('#modal-recovery.open', { timeout: 8000 });
  const recCode = await recPage.textContent('#rec-code-display');
  await recPage.click('#btn-rec-ack');
  const sigueAbierto = await recPage.evaluate(() => document.getElementById('modal-recovery').classList.contains('open'));
  await recPage.fill('#rec-confirm-4', (recCode || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
  await recPage.click('#btn-rec-ack');
  ok('Recetario v1.15 crea la cuenta con PIN, muestra el código de 24 chars y solo se cierra al teclear sus 4 últimos', (recCode || '').replace(/-/g, '').trim().length === 24 && sigueAbierto, recCode);
  await recPage.click('#btn-go-pacientes');
  await recPage.fill('#px-nombres', 'Juanita');
  await recPage.fill('#px-apellidos', 'SecretaPrueba');
  await recPage.click('#btn-px-save');
  await recPage.waitForTimeout(500);
  await recPage.click('[data-tab="receta"]');
  await recPage.waitForTimeout(200);
  await recPage.fill('#rx-diag', 'faringo');
  await recPage.waitForSelector('.ra-cie10-menu .ra-cie10-opt', { timeout: 4000 });
  await recPage.locator('.ra-cie10-menu .ra-cie10-opt', { hasText: 'J03' }).first().click();
  const rxCiePick = await recPage.evaluate(() => ({ diag: document.getElementById('rx-diag').value, cie10: document.getElementById('rx-cie10').value }));
  ok('Recetario v1.20: autocompletado CIE-10 rellena diagnóstico y código (#rx-cie10)', /^J03/.test(rxCiePick.cie10) && rxCiePick.diag.length > 4, JSON.stringify(rxCiePick));
  await recPage.fill('#rx-diag', ''); await recPage.fill('#rx-cie10', '');
  await recPage.click('[data-tab="perfil"]');
  await recPage.evaluate(() => { const c = document.getElementById('sig-canvas'); const x = c.getContext('2d'); x.fillStyle = '#000'; x.fillRect(20, 20, 120, 40); });
  await recPage.evaluate(() => { const c = document.getElementById('sig-canvas'); c.dispatchEvent(new MouseEvent('mousedown', { clientX: 30, clientY: 30, bubbles: true })); c.dispatchEvent(new MouseEvent('mouseup', { bubbles: true })); });
  await recPage.click('#btn-sig-save');
  await recPage.waitForTimeout(500);
  const logoB64 = await recPage.evaluate(() => {
    const c = document.createElement('canvas'); c.width = 140; c.height = 80;
    const x = c.getContext('2d'); x.fillStyle = '#122b4a'; x.fillRect(0, 0, 140, 80);
    return c.toDataURL('image/png').split(',')[1];
  });
  await recPage.setInputFiles('#img-logo-file', { name: 'logo-prueba.png', mimeType: 'image/png', buffer: Buffer.from(logoB64, 'base64') });
  await recPage.waitForTimeout(600);
  const logoPrevShown = await recPage.evaluate(() => !document.getElementById('img-logo-prev').classList.contains('hidden') && /^data:image\//.test(document.getElementById('img-logo-prev').src || ''));
  ok('Recetario v1.5 guarda y muestra vista previa del logo cifrado', logoPrevShown);
  const recLs = await ls(recPage);
  const recKeysOk = Object.keys(recLs).filter((k) => k.startsWith('ra_v1_receta_')).length >= 5 && 'ra_v1_receta_imgs' in recLs;
  const unlTok = await recPage.evaluate(() => localStorage.getItem('ra_v1_receta_unlock_pin_token') || '');
  ok('Recetario v1.15: el registro del PIN existe, es cifrado y no contiene el PIN', unlTok.length > 50 && !unlTok.includes('482913'));
  const recNoClear = !Object.entries(recLs).some(([k, v]) => typeof v === 'string' && (/Juanita|SecretaPrueba/i.test(v) || (k.startsWith('ra_v1_receta_') && v.includes('data:image')) || (k.startsWith('ra_v1_med_') && v.includes('data:image'))));
  ok('Recetario no guarda nombres ni data:image en claro en localStorage', recKeysOk && recNoClear);
  const callsAfterReceta = JSON.parse(await (await fetch(PUENTE + '/__calls')).text()).length;
  ok('Recetario no llama al puente IA', callsAfterReceta === callsBeforeReceta);
  // Recetario v1.5: borrador ficticio de una especialidad -> #importar -> bóveda -> importar -> emitir (todo cifrado, nada en claro, sin errores)
  {
    const errsAntes = errs.length;
    const NOMBRE_F = 'Margarita FicticiaE2E';
    await recPage.evaluate((n) => {
      const ahora = Date.now();
      sessionStorage.setItem('ra_v1_receta_inbox', JSON.stringify({ formato: 'ra-receta-borrador', version: '1.0.0', id: 'b_E2ETEST01', creado: new Date(ahora).toISOString(), expira: new Date(ahora + 600000).toISOString(), origen: { app: 'mg', nombre: 'MG Assist', version: '1.5.6', protocolo: 'faringo' }, paciente: { nombre: n + ' Prueba', edad: 34, edadMeses: null, sexo: 'F', pesoKg: 70, tallaCm: 165, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: '' } }, diagnostico: { texto: 'Faringitis ficticia', cie10: 'J02.9' }, signos: { ta: '', fc: '', temp: '' }, items: [{ origenKey: 'amoxicilina', catId: 'amoxicilina', gen: 'Amoxicilina', pres: 'cápsulas de 500 mg', via: 'oral', dosis: '1 cápsula (500 mg)', mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: 'cápsulas', ind: '', sig: '1 cápsula cada 12 h por 10 días', grupoOrigen: '' }], indicaciones: 'Reposo ficticio', alertasOrigen: ['Aviso ficticio de la app'] }));
      localStorage.setItem('ra_v1_med_domicilio', 'Calle E2E 1, Centro');
    }, NOMBRE_F);
    await recPage.goto(BASE + '/apps/receta/index.html#importar');
    await recPage.waitForTimeout(900);
    const bloq = await recPage.evaluate(() => ({ inbox: !!sessionStorage.getItem('ra_v1_receta_inbox'), aviso: /Inicia sesión para revisarla/.test(document.getElementById('inbox-aviso-unlock').textContent), hash: location.hash }));
    ok('Recetario v1.5: con la bóveda bloqueada avisa «Inicia sesión para revisarla», conserva el borrador y limpia el hash', bloq.inbox && bloq.aviso && bloq.hash === '', JSON.stringify(bloq));
    await recPage.fill('#v-unlock-pin', '482913');
    await recPage.click('#btn-unlock-pin');
    await recPage.waitForSelector('#modal-importar.open', { timeout: 8000 });
    const hoja = await recPage.evaluate(() => ({ txt: document.getElementById('modal-importar').innerText, sel: document.getElementById('imp-px').value }));
    ok('Recetario v1.5: al abrir la bóveda aparece la hoja de importar con el paciente, el medicamento y el aviso ámbar', /Margarita FicticiaE2E/.test(hoja.txt) && /Amoxicilina/.test(hoja.txt) && /Aviso ficticio de la app/.test(hoja.txt) && hoja.sel === '__nuevo__', hoja.sel);
    await recPage.click('#btn-imp-ok');
    await recPage.waitForTimeout(500);
    const trasImp = await recPage.evaluate(() => ({ inbox: sessionStorage.getItem('ra_v1_receta_inbox'), nom: document.getElementById('px-nombres').value, ape: document.getElementById('px-apellidos').value, tab: (document.querySelector('.tab-pane.active') || {}).id }));
    ok('Recetario v1.5: importar borra el borrador y abre el formulario del paciente precargado (no lo guarda solo)', trasImp.inbox === null && trasImp.nom === 'Margarita' && /FicticiaE2E/.test(trasImp.ape) && trasImp.tab === 'tab-pacientes', JSON.stringify(trasImp));
    await recPage.click('#btn-px-save');
    await recPage.waitForTimeout(500);
    await recPage.click('[data-tab="receta"]');
    await recPage.waitForTimeout(300);
    const antesEmitir = await recPage.evaluate(() => ({ items: document.getElementById('rx-items-count').textContent, diag: document.getElementById('rx-diag').value, banner: document.getElementById('rx-px-banner').textContent }));
    const [dlRx] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-rx-emit-pdf')]);
    await recPage.waitForTimeout(900);
    const emitido = await recPage.evaluate(() => ({ kpi: document.getElementById('kpi-rx').textContent, volver: (document.getElementById('btn-origen-volver') || {}).textContent || '', inbox: sessionStorage.getItem('ra_v1_receta_inbox') }));
    const lsRx = await ls(recPage);
    const ssRx = await recPage.evaluate(() => Object.fromEntries(Object.keys(sessionStorage).map((k) => [k, sessionStorage.getItem(k)])));
    const enClaro = Object.entries(lsRx).concat(Object.entries(ssRx)).some(([k, v]) => typeof v === 'string' && /FicticiaE2E|Margarita/i.test(v));
    ok('Recetario v1.5: tras importar quedan 1 medicamento y el diagnóstico del borrador', antesEmitir.items === '1' && /Faringitis ficticia/.test(antesEmitir.diag) && /Margarita/.test(antesEmitir.banner), JSON.stringify(antesEmitir));
    ok('Recetario v1.5: emite la receta cifrada, el borrador sigue borrado y aparece «Volver a MG Assist»', !!dlRx && emitido.kpi === '1' && /Volver a MG Assist/.test(emitido.volver) && emitido.inbox === null && !!lsRx['ra_v1_receta_recetas'], JSON.stringify(emitido) + ' descarga=' + !!dlRx);
    ok('Recetario v1.5: ninguna clave ra_v1_* ni sessionStorage contiene el nombre ficticio en claro y no hay clave del borrador en localStorage', !enClaro && !('ra_v1_receta_inbox' in lsRx));
    const fluido = await recPage.evaluate(() => { const b = document.getElementById('btn-rx-repeat'); const r = document.getElementById('rx-recent');
      return { rep: b && !b.classList.contains('hidden') ? b.textContent : '', recientes: r && !r.classList.contains('hidden') ? r.querySelectorAll('.pill').length : 0 }; });
    ok('Recetario v1.9: tras emitir aparecen «Repetir su última receta» con el folio y «Usados recientemente»', /R-000001/.test(fluido.rep) && fluido.recientes >= 1, JSON.stringify(fluido));
    await recPage.click('#btn-rx-repeat'); await recPage.waitForTimeout(300);
    const repetida = await recPage.evaluate(() => ({ items: document.getElementById('rx-items-count').textContent, diag: document.getElementById('rx-diag').value }));
    ok('Recetario v1.9: «Repetir» carga la receta anterior como borrador', repetida.items === '1' && /Faringitis ficticia/.test(repetida.diag), JSON.stringify(repetida));
    await recPage.evaluate(() => { localStorage.removeItem('ra_v1_med_domicilio'); sessionStorage.removeItem('ra_v1_receta_inbox'); });
    ok('Recetario v1.5: sin errores de JavaScript durante el flujo de importar', errs.length === errsAntes, errs.slice(errsAntes).join(' ; '));
  }
  await recPage.selectOption('#rx-tpl-esp', 'derma');
  await recPage.waitForTimeout(150);
  const tplDermaN = await recPage.evaluate(() => ({ esp: document.getElementById('rx-tpl-esp').value, n: document.querySelectorAll('#rx-tpl-list .cat-row').length }));
  await recPage.selectOption('#rx-tpl-esp', 'tyo');
  await recPage.waitForTimeout(150);
  const tplTyoN = await recPage.evaluate(() => ({ esp: document.getElementById('rx-tpl-esp').value, n: document.querySelectorAll('#rx-tpl-list .cat-row').length }));
  await recPage.selectOption('#rx-tpl-esp', 'todas');
  // Recetario v1.24: Expediente por paciente + Nota SOAP cifrada (NOM-004) en #exp-timeline
  await recPage.click('[data-tab="pacientes"]'); await recPage.waitForTimeout(200);
  await recPage.locator('#px-list .js-px-exp').first().click();
  await recPage.waitForSelector('#modal-expediente.open', { timeout: 5000 });
  await recPage.click('#btn-exp-nota');
  await recPage.waitForSelector('#modal-nota.open', { timeout: 5000 });
  await recPage.fill('#nota-ta', '120/80'); await recPage.fill('#nota-peso', '70'); await recPage.fill('#nota-talla', '170');
  await recPage.fill('#nota-subj', 'Control evolutivo sin datos de alarma E2ENOTA99');
  await recPage.fill('#nota-expl', 'Campos pulmonares limpios, RCR rítmicos');
  await recPage.fill('#nota-diag', 'Hipertensión esencial (primaria)'); await recPage.fill('#nota-cie10', 'I10');
  await recPage.fill('#nota-plan', 'Continuar losartán 50 mg VO c/24 h');
  const [dlNota] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-nota-emit')]);
  await recPage.waitForTimeout(600);
  const expSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    lsNotas: localStorage.getItem('ra_v1_receta_notas') || '',
    imcTxt: (document.getElementById('nota-imc-pill') || {}).textContent || ''
  }));
  // Recetario v1.25: Historia Clínica NOM-004 (RAHC 1.0.0) desde Expediente -> ra_v1_receta_hc
  await recPage.click('#btn-exp-hc');
  await recPage.waitForSelector('#modal-hc.open', { timeout: 5000 });
  await recPage.fill('#hc-pa-motivo', 'E2EHC99 control integral');
  await recPage.fill('#hc-ex-peso', '70'); await recPage.fill('#hc-ex-talla', '170');
  await recPage.click('#hc-jump-bar [data-hcjump="hc-sec-apnp"]');
  await recPage.fill('#hc-apnp-cig', '20'); await recPage.fill('#hc-apnp-anios', '10');
  await recPage.fill('#hc-dx-input', 'Hipertensión esencial (primaria)'); await recPage.fill('#hc-dx-cie10', 'I10');
  await recPage.click('#btn-hc-dx-add');
  const [dlHc] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-hc-save')]);
  await recPage.waitForTimeout(600);
  const hcSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    sum: (document.getElementById('exp-summary') || {}).innerText || '',
    lsHc: localStorage.getItem('ra_v1_receta_hc') || '',
    itTxt: (document.getElementById('hc-it-pill') || {}).textContent || '',
    imcTxt: (document.getElementById('hc-imc-pill') || {}).textContent || ''
  }));
  // Recetario v1.26: Gráficas SVG de vitales, Consentimiento NOM-004 (CI-000001) y Resumen clínico PDF
  await recPage.click('#btn-exp-consent');
  await recPage.waitForSelector('#modal-consent.open', { timeout: 5000 });
  await recPage.selectOption('#ci-tpl', 'proc_menor');
  await recPage.fill('#ci-diag', 'Herida superficial de antebrazo');
  await recPage.fill('#ci-cie10', 'S51.9');
  await recPage.fill('#ci-obs', 'E2ECI99');
  const [dlCi] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-ci-emit')]);
  await recPage.waitForTimeout(450);
  const [dlRes] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-exp-resumen')]);
  await recPage.waitForTimeout(300);
  const ciSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    lsCi: localStorage.getItem('ra_v1_receta_consent') || '',
    svgN: document.querySelectorAll('#exp-chart-host svg').length,
    vBadge: (document.getElementById('exp-vitals-badge') || {}).textContent || ''
  }));
  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  ok('Recetario v1.25: Historia clínica HC-000001 con IT 10 pq-año, IMC 24.2 y PDF cifrada en ra_v1_receta_hc', !!dlHc && /HC-000001/.test(hcSt.tl) && /HC \d+\/11/.test(hcSt.sum) && /IT:\s*10/.test(hcSt.itTxt) && /IMC:\s*24\.2/.test(hcSt.imcTxt) && hcSt.lsHc.length > 40 && !/E2EHC99/i.test(hcSt.lsHc), JSON.stringify({ dl: !!dlHc, it: hcSt.itTxt, hasHc: /HC-000001/.test(hcSt.tl) }));
  ok('Recetario v1.26: Gráfica SVG vitales, Consentimiento CI-000001 cifrado y Resumen clínico PDF', !!dlCi && !!dlRes && ciSt.svgN === 1 && /CI-000001/.test(ciSt.tl) && ciSt.lsCi.length > 40 && !/E2ECI99|S51\.9/i.test(ciSt.lsCi), JSON.stringify({ dlCi: !!dlCi, dlRes: !!dlRes, svgN: ciSt.svgN, vBadge: ciSt.vBadge }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), null, { timeout: 60000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  const recFase4Ui = await recPage.evaluate(() => !!document.getElementById('modal-resultado') && !!document.getElementById('btn-exp-res') && !!document.querySelector('#exp-filter [data-efilt="resultado"]') && !!document.getElementById('px-anafilaxia-bl'));
  ok('Recetario v1.74: 222 plantillas en 15 esp., Expediente Fase 1–4 (#modal-resultado) y 192/192 pruebas (Consultorio Lite/R1/PDE5/dosis canónicas)', recFase4Ui && tplDermaN.n === 15 && tplTyoN.n === 13 && /192\/192 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ recFase4Ui, tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  await recPage.evaluate(() => navigator.serviceWorker && navigator.serviceWorker.ready).catch(() => {});
  await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.74')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: su caché incluye el módulo FHIR R4 y activos clínicos', ['/core/ra-core-1.1.js', '/core/ra-hc-1.0.js', '/core/ra-cie10-1.0.js', '/core/ra-cloud-1.0.js', '/core/ra-fhir-r4-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try {
    await recPage.reload(); await recPage.waitForTimeout(600);
    recOff = await recPage.evaluate(async () => {
      const base = typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length);
      const sinEsperar = typeof window.jspdf === 'undefined' && typeof window.RACIE10 === 'undefined'; // v1.62: la entrada no los espera
      const carga = (src) => new Promise((listo) => { const s = document.createElement('script'); s.src = src; s.onload = () => listo(true); s.onerror = () => listo(false); document.head.appendChild(s); });
      const pdf = (await carga('./jspdf.umd.min.js')) && Boolean(window.jspdf && window.jspdf.jsPDF);
      const cie = (await carga('../../core/ra-cie10-1.0.js')) && Boolean(window.RACIE10 && window.RACIE10.count() >= 13000);
      return base + ' ' + sinEsperar + ' ' + pdf + ' ' + cie;
    });
  } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario v1.74 sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos y 194 plantillas adulto; abre sin esperar jsPDF ni CIE-10 y ambos cargan sin red desde la caché', /^object 1\.1\..* object 403 194 true true true$/.test(recOff), recOff);
  const recFhirOffline = await recPage.evaluate(() => Boolean(window.RAFhirR4 && window.RAFhirR4.VERSION === '1.0.1'));
  ok('Recetario: exportador FHIR R4 está cargado', recFhirOffline);
  const ctxRecSw = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxRecSw.route('**/core/**', (q) => q.abort());
  const pRecSw = await ctxRecSw.newPage();
  await pRecSw.goto(BASE + '/apps/receta/'); await pRecSw.waitForTimeout(1200);
  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).some((k) => k.startsWith('receta-assist-')) && !(await navigator.serviceWorker.getRegistration()); } catch (_) { return false; } });
  ok('Recetario: sw.js falla atómicamente en install si falta /core/ra-core-1.1.js', recSwAtomic);
  await ctxRecSw.close();
  ok('Recetario v1.31: selector clínico #px-anafilaxia-bl montado en Pacientes', recFase4Ui, JSON.stringify({ recFase4Ui }));

  // Flujo E2E universal de Nota clínica: UCI v1.10 -> #modal-nota-envio -> Recetario v1.29 #importar-nota -> #modal-nota-import (+ Crear paciente nuevo) -> #modal-nota -> emitir cifrada -> Volver a UCI Assist
  {
    const uciExp = await page('/apps/uci/');
    await uciExp.click('[data-tab="tab-notas"]');
    await uciExp.evaluate(() => document.querySelectorAll('#tab-notas details').forEach((d) => { d.open = true; }));
    await uciExp.fill('#nota-dx', 'Choque séptico E2E (R57.2)');
    await uciExp.fill('#nota-input', 'Paciente en destete paulatino de norepinefrina');
    await uciExp.fill('#nv-ta', '114/74');
    await uciExp.click('#btn-nota-expediente');
    await uciExp.waitForSelector('#modal-nota-envio.open', { timeout: 4000 });
    const modalUciOpen = await uciExp.evaluate(() => document.getElementById('modal-nota-envio').classList.contains('open'));
    await Promise.all([uciExp.waitForNavigation({ timeout: 8000 }), uciExp.click('#btn-nota-envio-send')]);
    await uciExp.waitForTimeout(700);
    await uciExp.fill('#v-unlock-pin', '482913');
    await uciExp.click('#btn-unlock-pin');
    await uciExp.waitForSelector('#modal-nota-import.open', { timeout: 8000 });
    const impTxt = await uciExp.textContent('#imp-nota-body');
    await uciExp.selectOption('#imp-nota-px', '__nuevo__');
    await uciExp.fill('#imp-nota-new-nom', 'Carlos');
    await uciExp.fill('#imp-nota-new-ape', 'MendezE2E');
    await uciExp.click('#btn-imp-nota-apply');
    await uciExp.waitForSelector('#modal-nota.open', { timeout: 5000 });
    const notaPre = await uciExp.evaluate(() => ({ dx: document.getElementById('nota-diag').value, cie: document.getElementById('nota-cie10').value, subj: document.getElementById('nota-subj').value, ta: document.getElementById('nota-ta').value }));
    const [dlUciNota] = await Promise.all([uciExp.waitForEvent('download', { timeout: 15000 }).catch(() => null), uciExp.click('#btn-nota-emit')]);
    await uciExp.waitForTimeout(600);
    const uciVolverTxt = await uciExp.evaluate(() => (document.getElementById('btn-nota-volver') || {}).textContent || '');
    const uciNotaLeak = Object.entries(await ls(uciExp)).some(([, v]) => typeof v === 'string' && /MendezE2E|Choque séptico E2E/i.test(v));
    ok('E2E Expediente universal: UCI v1.10 -> #modal-nota-import (alta paciente) -> Nota SOAP cifrada y Volver a UCI Assist', modalUciOpen && /UCI Assist/.test(impTxt) && notaPre.dx === 'Choque séptico E2E' && notaPre.cie === 'R57.2' && notaPre.ta === '114/74' && /norepinefrina/.test(notaPre.subj) && !!dlUciNota && /UCI Assist/.test(uciVolverTxt) && !uciNotaLeak, JSON.stringify({ impTxt: (impTxt || '').slice(0, 60), notaPre, dl: !!dlUciNota, uciVolverTxt, uciNotaLeak }));
    await uciExp.close();
  }

  // Escriba E3 anti-[object Object]: verificar opciones reales en Psiq, Urg, Geri, Anest y TyO
  {
    const scribaApps = [['psiq', psiqPage], ['urg', urg], ['geri', geri], ['anest', anest], ['tyo', tyo]];
    const badOpts = [];
    for (const [id, pg] of scribaApps) {
      await pg.evaluate(() => {
        const b = document.querySelector('#nota-scribe-host .ras-launch');
        if (b) b.click();
      });
      await pg.waitForTimeout(150);
      const st = await pg.evaluate(() => {
        const opts = Array.from(document.querySelectorAll('.ras-bg.open select.ras-in option')).map((o) => String(o.textContent || ''));
        const closeBtn = document.querySelector('.ras-bg.open .ras-hd button');
        if (closeBtn) closeBtn.click();
        return { n: opts.length, bad: opts.some((t) => !t.trim() || t.includes('[object Object]')), sample: opts.slice(1, 3).join(' | ') };
      });
      if (st.n < 5 || st.bad) badOpts.push(id + ':' + JSON.stringify(st));
    }
    ok('Escriba E3 (Psiq, Urg, Geri, Anest, TyO): selector de tipo de nota sin [object Object]', badOpts.length === 0, badOpts.join('; '));
  }

  // Piloto MG v1.6.15 Escriba 1.2: botón Escuchar abre consentimiento previo y no inicia grabación sin aceptar
  {
    await mg.evaluate(() => { const b = document.querySelector('#nota-scribe-host .ras-launch'); if (b) b.click(); });
    await mg.waitForTimeout(150);
    const s1 = await mg.evaluate(() => {
      const open = !!document.querySelector('.ras-bg.open');
      const esc = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => /Escuchar/.test(b.textContent || ''));
      const noRec0 = !Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      if (esc) esc.click();
      const hasConsent = !!document.querySelector('.ras-consent-box');
      const noRec1 = !Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      const can = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => b.textContent === 'Cancelar');
      if (can) can.click();
      const cl = document.querySelector('.ras-bg.open .ras-hd button');
      if (cl) cl.click();
      return { ver: window.RAScribe && window.RAScribe.version, open, hasEsc: !!esc, noRec0, hasConsent, noRec1, closed: !document.querySelector('.ras-bg.open') };
    });
    ok('MG v1.12 Escriba 1.2: consentimiento previo sin grabación activa antes de aceptar', s1.ver === '1.2.0' && s1.open && s1.hasEsc && s1.noRec0 && s1.hasConsent && s1.noRec1 && s1.closed, JSON.stringify(s1));
    await pagesA.pedi.evaluate(() => { const b = document.querySelector('#nota-scribe-host .ras-launch'); if (b) b.click(); });
    await pagesA.pedi.waitForTimeout(150);
    const pediS1 = await pagesA.pedi.evaluate(() => {
      const open = !!document.querySelector('.ras-bg.open');
      const esc = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => /Escuchar/.test(b.textContent || ''));
      if (esc) esc.click();
      const box = document.querySelector('.ras-consent-box');
      const hasTutor = box && /madre|padre|tutor/i.test(box.textContent || '');
      const noRec = !Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      const can = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => b.textContent === 'Cancelar');
      if (can) can.click();
      const cl = document.querySelector('.ras-bg.open .ras-hd button');
      if (cl) cl.click();
      return { ver: window.RAScribe && window.RAScribe.version, open, hasEsc: !!esc, hasConsent: !!box, hasTutor: !!hasTutor, noRec, closed: !document.querySelector('.ras-bg.open') };
    });
    ok('Pedi v1.25 Escriba 1.2: consentimiento nombra madre/padre/tutor sin grabación activa antes de aceptar', pediS1.ver === '1.2.0' && pediS1.open && pediS1.hasEsc && pediS1.hasConsent && pediS1.hasTutor && pediS1.noRec && pediS1.closed, JSON.stringify(pediS1));
    await psiqPage.evaluate(() => { const b = document.querySelector('#nota-scribe-host .ras-launch'); if (b) b.click(); });
    await psiqPage.waitForTimeout(150);
    const psiqS1 = await psiqPage.evaluate(() => {
      const open = !!document.querySelector('.ras-bg.open');
      const esc = Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Escuchar/.test(b.textContent || ''));
      const rec = Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      const cl = document.querySelector('.ras-bg.open .ras-hd button');
      if (cl) cl.click();
      return { ver: window.RAScribe && window.RAScribe.version, open, hasEsc: esc, noRec: !rec, closed: !document.querySelector('.ras-bg.open') };
    });
    ok('Psiq v1.18 Escriba 1.2: audio apagado por defecto (sin botón Escuchar ni grabación)', psiqS1.ver === '1.2.0' && psiqS1.open && !psiqS1.hasEsc && psiqS1.noRec && psiqS1.closed, JSON.stringify(psiqS1));
    await tyo.evaluate(() => { const b = document.querySelector('#nota-scribe-host .ras-launch'); if (b) b.click(); });
    await tyo.waitForTimeout(150);
    const tyoS1 = await tyo.evaluate(() => {
      const open = !!document.querySelector('.ras-bg.open');
      const esc = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => /Escuchar/.test(b.textContent || ''));
      const noRec0 = !Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      if (esc) esc.click();
      const hasConsent = !!document.querySelector('.ras-consent-box');
      const noRec1 = !Array.from(document.querySelectorAll('.ras-bg.open button')).some((b) => /Detener y transcribir/.test(b.textContent || ''));
      const can = Array.from(document.querySelectorAll('.ras-bg.open button')).find((b) => b.textContent === 'Cancelar');
      if (can) can.click();
      const cl = document.querySelector('.ras-bg.open .ras-hd button');
      if (cl) cl.click();
      return { ver: window.RAScribe && window.RAScribe.version, open, hasEsc: !!esc, hasConsent, noRec: noRec0 && noRec1, closed: !document.querySelector('.ras-bg.open') };
    });
    ok('TyO v75 Escriba 1.2: consentimiento previo sin grabación activa antes de aceptar', tyoS1.ver === '1.2.0' && tyoS1.open && tyoS1.hasEsc && tyoS1.hasConsent && tyoS1.noRec && tyoS1.closed, JSON.stringify(tyoS1));
  }

  // Hub v0.22 RAMetrics 1.0 (Modo A sin red): opt-in apagado por defecto, vista previa obligatoria, feedback numérico y reinicio
  {
    await hub.click('#btn-settings');
    await hub.waitForTimeout(200);
    const pil0 = await hub.evaluate(() => ({
      on: document.getElementById('piloto-optin').checked,
      copyDis: document.getElementById('btn-piloto-copy').disabled,
      dlDis: document.getElementById('btn-piloto-dl').disabled
    }));
    await hub.click('#piloto-optin');
    await hub.evaluate(() => { window.RAMetrics.recordEvent('scribe', 'texto', 1); });
    await hub.fill('#piloto-fb-min', '25');
    await hub.fill('#piloto-fb-ok', '4');
    await hub.fill('#piloto-fb-bugs', '0');
    await hub.click('#btn-piloto-fb-save');
    await hub.click('#btn-piloto-preview');
    await hub.waitForTimeout(150);
    const pil1 = await hub.evaluate(() => {
      const box = document.getElementById('piloto-preview-box').textContent || '';
      return {
        txt: box,
        copyDis: document.getElementById('btn-piloto-copy').disabled,
        dlDis: document.getElementById('btn-piloto-dl').disabled
      };
    });
    await hub.click('#btn-piloto-reset');
    await hub.click('#btn-piloto-reset-ok');
    await hub.click('#piloto-optin');
    const pil2 = await hub.evaluate(() => ({
      on: window.RAMetrics.isEnabled(),
      tot: window.RAMetrics.buildSummary().semanas_totales
    }));
    await hub.click('#btn-close-settings');
    ok('Hub v0.22 RAMetrics 1.0: opt-in apagado por defecto, vista previa JSON sin PII/red y reinicio inline', !pil0.on && pil0.copyDis && pil0.dlDis && /ra-piloto-resumen/.test(pil1.txt) && /manual-offline-sin-red/.test(pil1.txt) && !pil1.copyDis && !pil1.dlDis && !pil2.on && pil2.tot === 0, JSON.stringify({ pil0, pil2 }));
  }

  // Hub v0.22: modal legal offline (#modal-legal) — sin red, sin localStorage ni desbordamiento 390 px
  {
    const lsLegalBefore = JSON.stringify(await ls(hub));
    let legalNetCalls = 0;
    const onReq = () => { legalNetCalls++; };
    hub.on('request', onReq);
    await irA(hub, 'mas');
    await hub.evaluate(() => { const x = document.getElementById('ra-r-close'); if (x) x.click(); }); // el aviso flotante de Ritmo (recordatorios de las pruebas) puede tapar el pie de página
    await hub.click('#foot-open-legal');
    await hub.waitForSelector('#modal-legal.open', { timeout: 4000 });
    const leg1 = await hub.evaluate(() => {
      const m = document.getElementById('modal-legal');
      const dlg = m ? m.querySelector('.modal') : null;
      return {
        open: !!(m && m.classList.contains('open')),
        txt: m ? (m.textContent || '') : '',
        docOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        dlgOverflow: !!(dlg && dlg.scrollWidth > dlg.clientWidth)
      };
    });
    await hub.click('#btn-close-legal');
    await hub.waitForTimeout(150);
    const closedByBtn = await hub.evaluate(() => !document.getElementById('modal-legal').classList.contains('open'));
    await hub.click('#btn-settings');
    await hub.waitForSelector('#modal-settings.open', { timeout: 4000 });
    await hub.click('#btn-open-legal');
    await hub.waitForSelector('#modal-legal.open', { timeout: 4000 });
    const fromCfg = await hub.evaluate(() => ({
      cfgClosed: !document.getElementById('modal-settings').classList.contains('open'),
      legalOpen: document.getElementById('modal-legal').classList.contains('open')
    }));
    await hub.keyboard.press('Escape');
    await hub.waitForTimeout(150);
    const closedByEsc = await hub.evaluate(() => !document.getElementById('modal-legal').classList.contains('open'));
    hub.off('request', onReq);
    const lsLegalAfter = JSON.stringify(await ls(hub));
    const hasFields = [
      'Dr. Edgar Leonardo Garduño Martínez',
      'Álvaro Obregón 366',
      'Moroleón, Guanajuato',
      '442 506 2370',
      'edgargm331@gmail.com',
      'Aviso de privacidad',
      'Términos de uso',
      'Aviso para pacientes'
    ].every((s) => leg1.txt.includes(s));
    ok(
      'Hub v0.22: modal legal offline (Aviso de Privacidad, Términos y Escriba) sin red/localStorage/overflow',
      leg1.open && hasFields && !/POR PRECISAR/i.test(leg1.txt) && !leg1.docOverflow && !leg1.dlgOverflow && closedByBtn && fromCfg.cfgClosed && fromCfg.legalOpen && closedByEsc && legalNetCalls === 0 && lsLegalBefore === lsLegalAfter,
      JSON.stringify({ docOverflow: leg1.docOverflow, dlgOverflow: leg1.dlgOverflow, closedByBtn, fromCfg, closedByEsc, legalNetCalls })
    );
  }

  // MG v1.7 Salud mental: ítem 9 PHQ-9 enlaza C-SSRS, candado anti-minimización y envío NOM-025 a nota
  {
    await mg.evaluate(() => { document.querySelector('.nav-btn[data-tab="tab-calc"]').click(); });
    await abreGrupoMg(mg, 'sm-subnav'); await mg.click('#sm-subnav [data-calc="phq9"]');
    await mg.selectOption('#phq9-q9', '1');
    await mg.waitForTimeout(150);
    const phqAlert = await mg.evaluate(() => {
      const t = document.getElementById('phq9-res').textContent || '';
      return /800 911 2000/.test(t) && !!document.getElementById('btn-phq9-cssrs');
    });
    await mg.click('#btn-phq9-cssrs');
    await mg.waitForTimeout(150);
    await mg.selectOption('#cssrs-q1', 'no');
    const cssrsInc = await mg.evaluate(() => {
      const t = document.getElementById('cssrs-res').textContent || '';
      return document.getElementById('calc-cssrs').classList.contains('active') && /Evaluación incompleta/.test(t) && !/sin riesgo suicida/i.test(t);
    });
    await mg.selectOption('#cssrs-q5', 'si');
    await mg.click('#btn-cssrs-note');
    await mg.waitForTimeout(150);
    const cssrsNota = await mg.evaluate(() => {
      const resTxt = document.getElementById('cssrs-res').textContent || '';
      const notaTxt = document.getElementById('nota-input').value || '';
      return /CANDADO ROJO/.test(resTxt) && /Alto/.test(resTxt) && /\[No evaluado\]/.test(notaTxt) && /NOM-025-SSA2-2014/.test(notaTxt);
    });
    ok('MG v1.7 Salud mental: PHQ-9 ítem 9 -> C-SSRS, candado anti-minimización y candado rojo NOM-025 en nota', phqAlert && cssrsInc && cssrsNota, JSON.stringify({ phqAlert, cssrsInc, cssrsNota }));
  }

  // MG v1.8 Prevención del adulto: tamizajes NOM-041/NOM-014, vacunas embarazo sin vivas + Tdpa, y OMS MEC en nota
  {
    await mg.evaluate(() => { document.querySelector('.nav-btn[data-tab="tab-calc"]').click(); });
    await abreGrupoMg(mg, 'prev-subnav'); await mg.click('#prev-subnav [data-calc="tamizaje"]');
    await mg.fill('#tam-edad', '45');
    await mg.selectOption('#tam-sexo', 'F');
    const tamOk = await mg.evaluate(() => {
      const t = document.getElementById('tamizaje-res').textContent || '';
      return /NOM-041/.test(t) && /NOM-014/.test(t);
    });
    await abreGrupoMg(mg, 'prev-subnav'); await mg.click('#prev-subnav [data-calc="vacunas"]');
    await mg.evaluate(() => {
      const cb = document.getElementById('vac-emb');
      if (!cb.checked) cb.click();
    });
    const vacOk = await mg.evaluate(() => {
      const t = document.getElementById('vacunas-res').textContent || '';
      return /CONTRAINDICADAS vacunas vivas atenuadas/.test(t) && /Tdpa/.test(t);
    });
    await abreGrupoMg(mg, 'prev-subnav'); await mg.click('#prev-subnav [data-calc="planfam"]');
    await mg.evaluate(() => {
      const cb = document.getElementById('pf-migrana-aura');
      if (!cb.checked) cb.click();
    });
    await mg.click('#btn-planfam-note');
    await mg.waitForTimeout(150);
    const pfOk = await mg.evaluate(() => {
      const t = document.getElementById('planfam-res').textContent || '';
      const n = document.getElementById('nota-input').value || '';
      return /Categoría 4/.test(t) && /Categoría 1/.test(t) && /OMS MEC/.test(n);
    });
    ok('MG v1.8 Prevención: tamizajes NOM-041/014, vacunación en embarazo sin vivas + Tdpa y OMS MEC en nota', tamOk && vacOk && pfOk, JSON.stringify({ tamOk, vacOk, pfOk }));

    // MG v1.10 Materno-infantil: Control prenatal (NOM-007) y Niño sano (NOM-031 / CENSIA)
    await abreGrupoMg(mg, 'matinf-subnav'); await mg.click('#matinf-subnav [data-calc="prenatal"]');
    await mg.fill('#pn-sdg', '25');
    await mg.check('#pn-aas-riesgo');
    await mg.check('#pn-rh-neg');
    const pnOk = await mg.evaluate(() => {
      const t = document.getElementById('prenatal-res')?.innerText || '';
      return /150 mg/.test(t) && /anti-D/.test(t);
    });
    await abreGrupoMg(mg, 'matinf-subnav'); await mg.click('#matinf-subnav [data-calc="ninosano"]');
    await mg.fill('#ns-edad-m', '8');
    await mg.check('#ns-miel');
    const nsOk = await mg.evaluate(() => /botulismo infantil/.test(document.getElementById('ninosano-res')?.innerText || '') && !!document.querySelector('#ninosano-res .alert.danger'));
    ok('MG v1.10 Materno-infantil: Control prenatal NOM-007 (AAS + Rh) y candado botulismo infantil por miel < 12 m', pnOk && nsOk, JSON.stringify({ pnOk, nsOk }));

    // MG v1.11 Documentos clínicos: candado certificado, incapacidad IMSS/ISSSTE y referencia NOM-004 §9
    await abreGrupoMg(mg, 'docs-subnav'); await mg.click('#docs-subnav [data-calc="docclin"]');
    await mg.fill('#dc-px-nombre', 'Paciente E2E');
    const docBloqOk = await mg.evaluate(() => /Bloqueado/.test(document.getElementById('docclin-badge')?.textContent || ''));
    await mg.selectOption('#dc-tipo', 'incapacidad');
    await mg.fill('#dc-inc-dias', '3');
    await mg.fill('#dc-inc-justif', 'Reposo temporal E2E');
    const docIncOk = await mg.evaluate(() => {
      const p = document.getElementById('docclin-preview')?.textContent || '';
      return /NO sustituye/.test(p) && /IMSS, ISSSTE/.test(p);
    });
    await mg.selectOption('#dc-tipo', 'referencia');
    await mg.fill('#dc-ref-recibe', 'HG Urgencias');
    await mg.fill('#dc-ref-motivo', 'Dolor torácico');
    const docRefOk = await mg.evaluate(() => /CONTRARREFERENCIA/.test(document.getElementById('docclin-preview')?.textContent || ''));
    ok('MG v1.11 Documentos clínicos: candado certificado sin EF, cláusula IMSS/ISSSTE y referencia NOM-004 §9', docBloqOk && docIncOk && docRefOk, JSON.stringify({ docBloqOk, docIncOk, docRefOk }));

    // MG v1.12 Protocolos ambulatorios: Obesidad NOM-008, Adulto mayor STEADI/Beers e interacciones críticas, y Respiratorio SpO2
    await abreGrupoMg(mg, 'amb-subnav'); await mg.click('#amb-subnav [data-calc="obesidad"]');
    await mg.fill('#ob-peso', '58');
    await mg.fill('#ob-talla', '148');
    await mg.selectOption('#ob-sexo', 'F');
    await mg.fill('#ob-cintura', '84');
    const obOk = await mg.evaluate(() => {
      const t = document.getElementById('obesidad-res')?.innerText || '';
      return /Obesidad/.test(t) && /POR PRECISAR/.test(t);
    });
    await abreGrupoMg(mg, 'amb-subnav'); await mg.click('#amb-subnav [data-calc="amcaidas"]');
    await mg.check('#am-triple');
    await mg.check('#am-nitrato-pde5');
    const amOk = await mg.evaluate(() => {
      const t = document.getElementById('amcaidas-res')?.innerText || '';
      return /TRIPLE WHAMMY/.test(t) && /PDE5/.test(t);
    });
    await abreGrupoMg(mg, 'amb-subnav'); await mg.click('#amb-subnav [data-calc="respamb"]');
    await mg.fill('#ra-spo2', '89');
    await mg.fill('#ra-fr', '24');
    const raOk = await mg.evaluate(() => /HIPOXEMIA/.test(document.getElementById('respamb-res')?.innerText || '') && !!document.querySelector('#respamb-res .alert.danger'));
    ok('MG v1.12 Protocolos ambulatorios: Obesidad NOM-008, Adulto mayor Triple Whammy/PDE5 y candado SpO2', obOk && amOk && raOk, JSON.stringify({ obOk, amOk, raOk }));
  }

  // Historia Clínica NOM-004 Tanda 1 (Plantilla A: GyO v1.21, Pedi v1.24, ORL v1.15, Oftalmo v1.15, Radio v1.12)
  {
    await pagesA.gyo.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-notas"]');
      if (t) t.click();
      const b = document.getElementById('btn-ra-hc-open');
      if (b) b.click();
    });
    await pagesA.gyo.waitForSelector('#ra-hc-modal.open');
    await pagesA.gyo.fill('#rahc-spec-fum', '2026-10-15');
    await pagesA.gyo.fill('#rahc-spec-sdg_fpp', '30.2 SDG');
    await pagesA.gyo.click('#btn-ra-hc-to-nota');
    await pagesA.gyo.waitForTimeout(150);
    const gyoHcOk = await pagesA.gyo.evaluate(() => {
      const nota = (document.getElementById('nota-input') && document.getElementById('nota-input').value) || '';
      const raw = JSON.parse(localStorage.getItem('ra_v1_gyo_hc') || '{}');
      const docs = Object.values(raw);
      const doc = docs[0] || null;
      return {
        hasNota: /SECCIÓN CLÍNICA/.test(nota) && /30\.2 SDG/.test(nota),
        valid: !!(doc && doc.firma && doc.firma.metodo === 'ninguna' && doc.identificacion && doc.identificacion.extendida === null),
        closed: !document.querySelector('#ra-hc-modal.open')
      };
    });
    ok('GyO v1.22 HC NOM-004: captura extensión gineco-obstétrica, agrega a nota y guarda sin firma electrónica', gyoHcOk.hasNota && gyoHcOk.valid && gyoHcOk.closed, JSON.stringify(gyoHcOk));

    const mounted = {};
    for (const id of ['pedi', 'orl', 'oftalmo', 'radio']) {
      mounted[id] = await pagesA[id].evaluate(() => !!(window.RAHC && window.RAHC.VERSION === '1.0.0' && window.RAHCUi && window.RAHCUi.version === '1.0.0' && document.getElementById('btn-ra-hc-open')));
    }
    await pagesA.radio.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-lect"]');
      if (t) t.click();
      const c = document.querySelector('[data-calc="informe"]');
      if (c) c.click();
      const b = document.getElementById('btn-ra-hc-open');
      if (b) b.click();
    });
    await pagesA.radio.waitForSelector('#ra-hc-modal.open');
    await pagesA.radio.fill('#rahc-spec-modalidad', 'TC de tórax');
    await pagesA.radio.click('#btn-ra-hc-to-nota');
    await pagesA.radio.waitForTimeout(150);
    const radioHcOk = await pagesA.radio.evaluate(() => {
      const inf = (document.getElementById('radio-informe-input') && document.getElementById('radio-informe-input').value) || '';
      const raw = JSON.parse(localStorage.getItem('ra_v1_radio_hc') || '{}');
      const doc = Object.values(raw)[0] || null;
      return {
        hasInf: /SECCIÓN CLÍNICA/.test(inf) && /TC de tórax/.test(inf),
        valid: !!(doc && doc.extensiones && doc.extensiones.radio && doc.extensiones.radio.modalidad === 'TC de tórax' && doc.firma && doc.firma.metodo === 'ninguna')
      };
    });
    ok('Pedi/ORL/Oftalmo/Radio v1.x HC NOM-004: RAHCUi 1.0 montado y Radio agrega HC al informe', Object.values(mounted).every(Boolean) && radioHcOk.hasInf && radioHcOk.valid, JSON.stringify({ mounted, radioHcOk }));
  }

  // Historia Clínica NOM-004 Tanda 2 (Psiq v1.17, Geri v1.19, Anest v1.20, Urg v1.16)
  {
    await pages5.psiq.evaluate(() => {
      const t = document.querySelector('[data-tab="notas"]');
      if (t) t.click();
      const b = document.getElementById('btn-ra-hc-open');
      if (b) b.click();
    });
    await pages5.psiq.waitForSelector('#ra-hc-modal.open');
    await pages5.psiq.fill('#rahc-spec-afecto', 'Eutímico');
    await pages5.psiq.fill('#rahc-spec-riesgo_suicida', '');
    await pages5.psiq.click('#btn-ra-hc-to-nota');
    await pages5.psiq.waitForTimeout(150);
    const psiqHcOk = await pages5.psiq.evaluate(() => {
      const nota = (document.getElementById('nota-raw') && document.getElementById('nota-raw').value) || '';
      const raw = JSON.parse(localStorage.getItem('ra_v1_psiq_hc') || '{}');
      const doc = Object.values(raw)[0] || null;
      return {
        hasNota: /SECCIÓN CLÍNICA/.test(nota) && /Eutímico/.test(nota) && !/riesgo suicida/i.test(nota),
        valid: !!(doc && doc.firma && doc.firma.metodo === 'ninguna' && doc.extensiones && doc.extensiones.psiq && doc.extensiones.psiq.riesgo_suicida === undefined),
        closed: !document.querySelector('#ra-hc-modal.open')
      };
    });
    ok('Psiq v1.18 HC NOM-004: captura examen mental sin inventar riesgo suicida, agrega a nota y guarda sin firma electrónica', psiqHcOk.hasNota && psiqHcOk.valid && psiqHcOk.closed, JSON.stringify(psiqHcOk));

    const mounted2 = {};
    for (const id of ['geri', 'anest', 'urg']) {
      mounted2[id] = await pages5[id].evaluate(() => !!(window.RAHC && window.RAHC.VERSION === '1.0.0' && window.RAHCUi && window.RAHCUi.version === '1.0.0' && document.getElementById('btn-ra-hc-open')));
    }
    await pages5.anest.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-notas"]');
      if (t) t.click();
      const b = document.getElementById('btn-ra-hc-open');
      if (b) b.click();
    });
    await pages5.anest.waitForSelector('#ra-hc-modal.open');
    await pages5.anest.fill('#rahc-spec-asa', 'ASA II');
    await pages5.anest.fill('#rahc-spec-via_aerea', 'Mallampati I');
    await pages5.anest.click('#btn-ra-hc-to-nota');
    await pages5.anest.waitForTimeout(150);
    const anestHcOk = await pages5.anest.evaluate(() => {
      const nota = (document.getElementById('nota-editor') && document.getElementById('nota-editor').value) || '';
      const raw = JSON.parse(localStorage.getItem('anest_hc') || '{}');
      const doc = Object.values(raw)[0] || null;
      const sinRa = localStorage.getItem('ra_v1_anest_hc') === null;
      return {
        hasNota: /SECCIÓN CLÍNICA/.test(nota) && /Mallampati I/.test(nota),
        valid: !!(doc && doc.extensiones && doc.extensiones.anest && doc.extensiones.anest.asa === 'ASA II' && doc.firma && doc.firma.metodo === 'ninguna' && sinRa)
      };
    });
    ok('Geri/Anest/Urg v1.x HC NOM-004: RAHCUi 1.0 montado y Anest agrega NOM-006 a nota bajo clave anest_hc', Object.values(mounted2).every(Boolean) && anestHcOk.hasNota && anestHcOk.valid, JSON.stringify({ mounted2, anestHcOk }));

    // Tanda 3 HC NOM-004 (MI, Cx, Derma, UCI -> 15/15 completas)
    const mounted3 = {};
    for (const id of ['mi', 'cx', 'derma', 'uci']) {
      mounted3[id] = await pagesA[id].evaluate(() => !!(window.RAHC && window.RAHC.VERSION === '1.0.0' && window.RAHCUi && window.RAHCUi.version === '1.0.0' && document.getElementById('btn-ra-hc-open')));
    }
    const cacheT3 = await hub.evaluate(async () => {
      const checks = [];
      for (const cn of ['mi-assist-v1.36', 'cx-assist-v1.36', 'derma-assist-v1.23', 'uci-assist-v1.24']) {
        try {
          const ps = (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname);
          checks.push(['/core/ra-hc-1.0.js', '/core/ra-hc-ui-1.0.js', '/core/ra-hc-ui-1.0.css'].every((a) => ps.includes(a)));
        } catch (_) { checks.push(false); }
      }
      return checks.every(Boolean);
    });
    await pagesA.uci.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-notas"]');
      if (t) t.click();
      const b = document.getElementById('btn-ra-hc-open');
      if (b) b.click();
    });
    await pagesA.uci.waitForSelector('#ra-hc-modal.open');
    await pagesA.uci.fill('#rahc-spec-via_aerea_vm', 'AC/VC Vt 400 mL');
    await pagesA.uci.fill('#rahc-spec-hemodinamia', 'PAM 70 mmHg con norepinefrina');
    await pagesA.uci.click('#btn-ra-hc-to-nota');
    await pagesA.uci.waitForTimeout(150);
    const uciHcOk = await pagesA.uci.evaluate(() => {
      const nota = (document.getElementById('nota-input') && document.getElementById('nota-input').value) || '';
      const raw = JSON.parse(localStorage.getItem('ra_v1_uci_hc') || '{}');
      const doc = Object.values(raw)[0] || null;
      return {
        closed: !document.querySelector('#ra-hc-modal.open'),
        hasNota: /SECCIÓN CLÍNICA/.test(nota) && /AC\/VC Vt 400 mL/.test(nota),
        valid: !!(doc && doc.extensiones && doc.extensiones.uci && doc.extensiones.uci.via_aerea_vm === 'AC/VC Vt 400 mL' && doc.firma && doc.firma.metodo === 'ninguna')
      };
    });
    ok('MI/Cx/Derma/UCI HC NOM-004 (15/15 completas): RAHCUi 1.0 montado, cacheado y UCI agrega VM a nota bajo ra_v1_uci_hc', Object.values(mounted3).every(Boolean) && cacheT3 && uciHcOk.closed && uciHcOk.hasNota && uciHcOk.valid, JSON.stringify({ mounted3, cacheT3, uciHcOk }));
  }

  // Resident Study v1.0 (audio offline + deep-link multi-especialidad) y RAStudyLink 1.0 en TyO/MG/MI/Cx
  {
    const stDl = await page('/apps/study/#mod=mi&tema=cetoacidosis-diabetica');
    await stDl.addLocatorHandler(stDl.locator('#sheet.open #sheet-actions button', { hasText: 'Más tarde' }), async (b) => { await b.click(); await stDl.waitForTimeout(200); });
    await stDl.waitForSelector('#study-audio-bar', { timeout: 6000 }).catch(() => {}); /* si no aparece, lo marca la prueba de abajo y la corrida sigue hasta el final */
    const stV10 = await stDl.evaluate(async () => {
      const chip = (document.getElementById('mod-chip') || {}).textContent || '';
      const hasBack = Array.from(document.querySelectorAll('#tema-body a[href="../mi/"]')).some((a) => /Volver a MI/.test(a.textContent || ''));
      const bar = !!document.getElementById('study-audio-bar') && !!document.getElementById('btn-audio-play') && !!document.getElementById('audio-rate');
      const r = await window.STUDY_SELF_TEST_RUN();
      const res = r && (r.filter((x) => x.pass).length + '/' + r.length);
      return { chip, hasBack, bar, res };
    });
    await stDl.close();
    ok('Study v1.66: deep-link #mod=mi&tema=cetoacidosis-diabetica abre resumen con audio offline, «Volver a MI» y autodiagnóstico 108/108', stV10.chip === 'MI' && stV10.hasBack && stV10.bar && stV10.res === '109/109', JSON.stringify(stV10));

    const studyMounted = {};
    for (const [id, pg] of [['tyo', tyo], ['mg', mg], ['mi', pagesA.mi], ['cx', pagesA.cx]]) {
      studyMounted[id] = await pg.evaluate(() => !!(window.RAStudyLink && window.RAStudyLink.version === '1.0.0' && document.getElementById('btn-ra-study-open')));
    }
    const cacheMiCx = await hub.evaluate(async () => {
      const check = async (cn) => {
        try {
          const ps = (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname);
          return ['/core/ra-study-link-1.0.js', '/core/ra-study-link-1.0.css'].every((a) => ps.includes(a));
        } catch (_) { return false; }
      };
      return (await check('mi-assist-v1.36')) && (await check('cx-assist-v1.36'));
    });
    await tyo.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-notas"]');
      if (t) t.click();
    });
    await tyo.waitForSelector('#btn-ra-study-open', { timeout: 4000 });
    const lsBeforeSl = await ls(tyo);
    await tyo.click('#btn-ra-study-open');
    await tyo.waitForSelector('#ra-study-modal.open', { timeout: 4000 });
    const tyoModalOk = await tyo.evaluate(() => {
      const lnk = document.getElementById('ra-study-suggested-link');
      const href = lnk ? (lnk.getAttribute('href') || '') : '';
      return /^\.\.\/study\/#mod=tyo&tema=[a-z0-9-]+$/.test(href);
    });
    await tyo.click('#btn-ra-study-close');
    const lsAfterSl = await ls(tyo);
    const closedSl = !(await tyo.evaluate(() => !!document.querySelector('#ra-study-modal.open')));
    ok('RAStudyLink 1.0: montado y cacheado en TyO v75, MG v1.12, MI v1.22 y Cx v1.22; modal en TyO apunta a ../study/#mod=tyo&tema= sin escribir localStorage', Object.values(studyMounted).every(Boolean) && cacheMiCx && tyoModalOk && closedSl && JSON.stringify(lsBeforeSl) === JSON.stringify(lsAfterSl), JSON.stringify({ studyMounted, cacheMiCx, tyoModalOk, closedSl }));

    const slRestApps = [
      ['gyo', 'gyo-assist-v1.36', pagesA.gyo],
      ['pedi', 'pedi-assist-v1.40', pagesA.pedi],
      ['orl', 'orl-assist-v1.31', pagesA.orl],
      ['oftalmo', 'oftalmo-assist-v1.30', pagesA.oftalmo],
      ['radio', 'radio-assist-v1.26', pagesA.radio],
      ['derma', 'derma-assist-v1.23', pagesA.derma],
      ['uci', 'uci-assist-v1.24', pagesA.uci],
      ['psiq', 'psiq-assist-v1.32', pages5.psiq],
      ['geri', 'geri-assist-v1.33', pages5.geri],
      ['anest', 'anest-assist-v1.35', pages5.anest],
      ['urg', 'urg-assist-v1.31', pages5.urg]
    ];
    const studyRestMounted = {};
    for (const [id, , pg] of slRestApps) {
      studyRestMounted[id] = await pg.evaluate(() => !!(window.RAStudyLink && window.RAStudyLink.version === '1.0.0' && document.getElementById('btn-ra-study-open')));
    }
    const cacheRestOk = await hub.evaluate(async (cns) => {
      for (const cn of cns) {
        try {
          const ps = (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname);
          if (!['/core/ra-study-link-1.0.js', '/core/ra-study-link-1.0.css'].every((a) => ps.includes(a))) return cn;
        } catch (_) { return cn; }
      }
      return true;
    }, slRestApps.map((x) => x[1]));

    await pages5.urg.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-notas"]');
      if (t) t.click();
    });
    await pages5.urg.waitForSelector('#btn-ra-study-open', { timeout: 4000 });
    const urgLs0 = await ls(pages5.urg);
    await pages5.urg.click('#btn-ra-study-open');
    await pages5.urg.waitForSelector('#ra-study-modal.open', { timeout: 4000 });
    const urgModalOk = await pages5.urg.evaluate(() => /^\.\.\/study\/#mod=urg&tema=[a-z0-9-]+$/.test(((document.getElementById('ra-study-suggested-link') || {}).getAttribute && document.getElementById('ra-study-suggested-link').getAttribute('href')) || ''));
    await pages5.urg.click('#btn-ra-study-close');
    const urgClosedOk = !(await pages5.urg.evaluate(() => !!document.querySelector('#ra-study-modal.open')));
    const urgLsSame = JSON.stringify(urgLs0) === JSON.stringify(await ls(pages5.urg));

    await pagesA.radio.evaluate(() => {
      const t = document.querySelector('[data-tab="tab-lect"]');
      if (t) t.click();
      const c = document.querySelector('[data-calc="informe"]');
      if (c) c.click();
    });
    await pagesA.radio.waitForSelector('#btn-ra-study-open', { timeout: 4000 });
    const radioLs0 = await ls(pagesA.radio);
    await pagesA.radio.click('#btn-ra-study-open');
    await pagesA.radio.waitForSelector('#ra-study-modal.open', { timeout: 4000 });
    const radioModalOk = await pagesA.radio.evaluate(() => /^\.\.\/study\/#mod=radio&tema=[a-z0-9-]+$/.test(((document.getElementById('ra-study-suggested-link') || {}).getAttribute && document.getElementById('ra-study-suggested-link').getAttribute('href')) || ''));
    await pagesA.radio.click('#btn-ra-study-close');
    const radioClosedOk = !(await pagesA.radio.evaluate(() => !!document.querySelector('#ra-study-modal.open')));
    const radioLsSame = JSON.stringify(radioLs0) === JSON.stringify(await ls(pagesA.radio));

    ok('RAStudyLink 1.0 completo (15/15): montado y cacheado en GyO/Pedi/ORL/Oftalmo/Radio/Derma/UCI/Psiq/Geri/Anest/Urg; modales Urg y Radio apuntan sin escribir localStorage', Object.values(studyRestMounted).every(Boolean) && cacheRestOk === true && urgModalOk && urgClosedOk && urgLsSame && radioModalOk && radioClosedOk && radioLsSame, JSON.stringify({ studyRestMounted, cacheRestOk, urgModalOk, urgClosedOk, urgLsSame, radioModalOk, radioClosedOk, radioLsSame }));
  }

  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));
  // Hub v0.8: restaurar pide revisión, cancela sin cambios, restaura y se puede deshacer (datos ficticios)
  {
    const rp = await ctx.newPage(); rp.on('pageerror', (e) => errs.push('restaurar: ' + e.message));
    await rp.goto(BASE + '/'); await rp.waitForTimeout(600);
    const bovOrig = await rp.evaluate(() => localStorage.getItem('ra_v1_receta_boveda'));
    await rp.evaluate(() => { localStorage.setItem('ra_v1_orl_prueba_rest', 'ORIGINAL'); localStorage.setItem('ra_v1_uci_fichas', 'ORIGINAL'); localStorage.setItem('ra_v1_derma_fichas', 'ORIGINAL'); localStorage.setItem('ra_v1_proxy_token', 'tok-no-restaurar'); });
    await rp.click('#btn-settings'); await rp.waitForTimeout(300);
    await rp.fill('#bk-pass', 'frase-respaldo-e2e'); await rp.fill('#bk-pass2', 'frase-respaldo-e2e');
    const [dl] = await Promise.all([rp.waitForEvent('download'), rp.click('#btn-bk-export')]);
    const bkPath = require('path').join(require('os').tmpdir(), 'ra-e2e-respaldo.json'); await dl.saveAs(bkPath);
    await rp.evaluate(() => { localStorage.setItem('ra_v1_orl_prueba_rest', 'CAMBIADO'); localStorage.setItem('ra_v1_uci_fichas', 'CAMBIADO'); localStorage.setItem('ra_v1_derma_fichas', 'CAMBIADO'); localStorage.removeItem('ra_v1_proxy_token'); localStorage.setItem('ra_v1_receta_boveda', JSON.stringify({ v: 1, vaultId: 'v_actual_distinta' })); });
    const antes = await ls(rp);
    await rp.setInputFiles('#bk-file', bkPath); await rp.waitForSelector('#modal-restore.open', { timeout: 8000 });
    const rv = await rp.evaluate(() => ({ t: document.getElementById('modal-restore').innerText }));
    ok('Restaurar abre la hoja «Revisar antes de restaurar» con reemplazar/agregar y sin valores', /Revisar antes de restaurar/.test(rv.t) && /Se reemplazar/.test(rv.t) && !/ORIGINAL|CAMBIADO/.test(rv.t), rv.t.slice(0, 200).replace(/\n/g, ' | '));
    ok('Aviso rojo de otra bóveda del Recetario', !bovOrig || /otra bóveda del Recetario/.test(rv.t));
    ok('Antes de pulsar «Restaurar» NADA cambió en localStorage', JSON.stringify(await ls(rp)) === JSON.stringify(antes));
    await rp.click('#btn-rv-cancel'); await rp.waitForTimeout(200);
    ok('Cancelar no cambia nada', JSON.stringify(await ls(rp)) === JSON.stringify(antes) && !(await rp.evaluate(() => document.getElementById('modal-restore').classList.contains('open'))));
    await rp.setInputFiles('#bk-file', bkPath); await rp.waitForSelector('#modal-restore.open', { timeout: 8000 });
    await rp.click('#btn-rv-go'); await rp.waitForTimeout(300);
    const des = await ls(rp);
    ok('Restaurar escribe los valores del respaldo', des.ra_v1_orl_prueba_rest === 'ORIGINAL');
    ok('Restaurar devuelve las fichas propias de UCI y Derma', des.ra_v1_uci_fichas === 'ORIGINAL' && des.ra_v1_derma_fichas === 'ORIGINAL');
    ok('Nunca se restauran tokens ni apikey', !('ra_v1_proxy_token' in des));
    ok('El toast ofrece «Deshacer»', await rp.evaluate(() => !!document.querySelector('#toast .toast-act')));
    await rp.click('#toast .toast-act'); await rp.waitForTimeout(200);
    const und = await ls(rp);
    ok('Deshacer devuelve exactamente los valores previos', und.ra_v1_orl_prueba_rest === 'CAMBIADO' && und.ra_v1_uci_fichas === 'CAMBIADO' && und.ra_v1_derma_fichas === 'CAMBIADO' && JSON.stringify(und) === JSON.stringify(antes));
    await rp.evaluate(() => { localStorage.removeItem('ra_v1_orl_prueba_rest'); localStorage.removeItem('ra_v1_uci_fichas'); localStorage.removeItem('ra_v1_derma_fichas'); });
    await rp.evaluate((b) => { if (b === null) localStorage.removeItem('ra_v1_receta_boveda'); else localStorage.setItem('ra_v1_receta_boveda', b); }, bovOrig);
    await rp.close();
  }
  console.log(`\nResumen: ${pass} bien · ${fail} con falla`);
  await b.close();
})();
