// Ejecutar con BASE apuntando a la raíz de Resident Assist.
const { launch } = require('./_pw.cjs');
const assert = require('node:assert/strict');
const base = process.env.BASE || 'http://127.0.0.1:8111';
(async () => {
  const browser = await launch();
  const errors = [];
  try {
    const ctx = await browser.newContext({ viewport: { width: 375, height: 812 } });
    const page = await ctx.newPage();
    page.setDefaultTimeout(11000);
    page.on('pageerror', e => errors.push(e.message));
    const screen = async (nombre) => {
      if (process.env.STUDY_CAPTURAS) await page.screenshot({ animations: 'disabled', path: process.env.STUDY_CAPTURAS + '/' + nombre + '.png' });
      const width = await page.evaluate(() => [document.documentElement.scrollWidth, innerWidth]);
      assert(width[0] <= width[1], nombre + ' ' + width);
    };
    await page.goto(base + '/apps/study/');
    await page.waitForSelector('#tab-temario.active #temario-list .topic');
    await page.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 60000 });
    await page.waitForFunction(() => document.documentElement.dataset.sinInternet === 'listo', null, { timeout: 300000 }); // lecciones guardadas por partes (v1.36)
    await page.evaluate(() => fetch('./galeria/ao-yesos-ferulas.mp4').then(r => r.arrayBuffer()));
    await ctx.setOffline(true);
    await screen('galeria');
    assert.equal(await page.locator('#panel-filtros').isVisible(), false);
    await page.setViewportSize({ width: 1280, height: 820 });
    await screen('biblioteca-escritorio');
    await page.click('[data-indice-bloque="R1-3"]');
    assert.equal(await page.locator('#temario-list .topic').count(), 5);
    await page.click('#quitar-filtro');
    await page.setViewportSize({ width: 320, height: 650 });
    await screen('biblioteca-minima');
    await page.fill('#temario-q', 'USG supraespinoso');
    await page.locator('#temario-list .topic').first().waitFor();
    assert.equal(await page.locator('#temario-list .topic').first().getAttribute('data-slug'), 'evaluacion-imagen-musculoesqueletica');
    await screen('busqueda');
    await page.press('#temario-q', 'Enter');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'lectura-7');
    await page.waitForFunction(() => getComputedStyle(document.querySelector('#tab-tema')).getPropertyValue('--leido').trim() > 0);
    await screen('apartado');
    await page.click('#tema-back');
    assert.equal(await page.inputValue('#temario-q'), 'USG supraespinoso');
    await page.fill('#temario-q', '');
    await page.click('[data-retomar]');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'lectura-7');
    await page.click('#tema-back');
    await page.fill('#temario-q', 'ferlua');
    assert.equal(await page.locator('#temario-list .topic').first().getAttribute('data-slug'), 'ao-yesos-ferulas');
    await page.fill('#temario-q', '');
    await page.setViewportSize({ width: 375, height: 812 });
    const bloque = async value => {
      if (!await page.locator('#galeria-filtro').isVisible()) await page.click('#filtros-toggle');
      await page.selectOption('#galeria-filtro', value);
    };
    await page.click('#btn-theme');
    await bloque('R1-3');
    assert.equal(await page.locator('#temario-list .topic').count(), 5);
    await page.click('#temario-list [data-slug="ao-yesos-ferulas"]');
    await screen('lectura');
    const size = () => page.locator('#tema-body .intro').evaluate(x => parseFloat(getComputedStyle(x).fontSize));
    assert.equal(await size(), 19);
    await page.click('#opciones-letra summary');
    await page.click('#lector-mas');
    assert.equal(await size(), 21);
    await page.locator('#tema-body [data-ampliar]').first().click();
    await page.click('#visor-mas');
    assert.equal(await page.locator('#visor-zoom').textContent(), '150%');
    await page.keyboard.press('Escape');
    assert.equal(await page.locator('#visor').isVisible(), false);
    await page.selectOption('#lector-indice', 'lectura-1');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'lectura-1');
    assert(await page.evaluate(() => document.querySelector('#lectura-1').getBoundingClientRect().top >= document.querySelector('.reader-nav').getBoundingClientRect().bottom - 1));
    await screen('lectura-apartado');
    await page.click('#tema-back');
    assert.equal(await page.inputValue('#galeria-filtro'), 'R1-3');
    await page.click('#temario-list [data-slug="ao-yesos-ferulas"]');
    assert.equal(await size(), 21);
    await page.click('#opciones-letra summary');
    await page.click('#lector-mas');
    await page.click('#lector-mas');
    assert.equal(await size(), 28);
    await page.click('.video-main summary');
    assert.equal(await page.locator('.study-figure img').count(), 14);
    assert.equal(await page.locator('.sum-sec ol').count(), 9);
    assert(await page.locator('.study-figure img').evaluateAll(images => images.every(i => i.complete && i.naturalWidth > 0)));
    const caps = require('../apps/study/galeria/tyo-r1-b3.json')[3].video.capitulos;
    const tobillo = caps.find(c => c.titulo === 'Férulas de tobillo');
    await page.selectOption('#video-capitulo', String(tobillo.inicio));
    await page.waitForFunction(t => {
      const v = document.querySelector('video');
      return v.duration >= 600 && v.currentTime > t && v.currentTime < t + 6 && v.readyState >= 2;
    }, tobillo.inicio);
    for (const [width, height] of [[320,620],[390,844],[768,1024],[860,390],[1280,800]]) {
      await page.setViewportSize({ width, height });
      const v = await page.locator('video').boundingBox();
      assert(v.width >= Math.min(width - 60, 730), JSON.stringify(v));
      await screen('lectura-' + width);
    }
    await page.evaluate(() => { document.querySelector('video').currentTime = 37; return document.querySelector('video').play(); });
    await page.waitForFunction(() => document.querySelector('video').currentTime >= 37.2);
    await page.click('.video-main summary');
    await page.waitForFunction(() => document.querySelector('video').paused);
    await page.click('#tema-back');
    await page.click('#temario-list [data-slug="ao-yesos-ferulas"]');
    await page.click('.video-main summary');
    await page.click('#video-seguir');
    await page.waitForFunction(() => document.querySelector('video').currentTime >= 37);
    await page.click('#tema-back');
    const abrirEjercicio = async (slug, filtro = 'R1-1') => {
      await bloque(filtro);
      await page.click('#temario-list [data-slug="' + slug + '"]');
      const lab = page.locator('.study-lab');
      const id = await lab.getAttribute('id');
      await page.selectOption('#lector-indice', id);
      assert.equal(await page.evaluate(() => document.activeElement.id), id);
      assert(await page.locator('.reader-focus').count() > 3);
      assert.equal(await page.locator('#toast.show').count(), 0, 'Se canceló la reproducción al salir del tema');
      await screen('laboratorio-' + slug);
      return lab;
    };
    const mover = async (lab, nombre, valor) => {
      await lab.getByRole('slider', { name: nombre, exact: true }).evaluate((input, x) => {
        input.value = x;
        input.dispatchEvent(new Event('input', { bubbles: true }));
      }, valor);
    };
    const valores = lab => lab.locator('dd').allTextContents();
    await page.setViewportSize({ width: 320, height: 650 });
    let lab = await abrirEjercicio('bases-biomecanica');
    assert.deepEqual(await valores(lab), ['10 MPa', '2,000 N/mm', '0.1 mm', '0.1 %']);
    await mover(lab, 'Área', 40);
    assert.deepEqual(await valores(lab), ['5 MPa', '4,000 N/mm', '0.05 mm', '0.05 %']);
    await mover(lab, 'Longitud', 200);
    assert.equal((await valores(lab))[1], '2,000 N/mm');
    await mover(lab, 'Fuerza', 500);
    assert.equal((await valores(lab))[0], '12.5 MPa');
    await lab.locator('.lab-reset').click();
    assert.equal((await valores(lab))[0], '10 MPa');
    await page.setViewportSize({ width: 390, height: 844 });
    await lab.evaluate(e => e.scrollIntoView({block:'start'}));
    await screen('laboratorio-barra');
    await page.click('#tema-back');
    lab = await abrirEjercicio('bases-consolidacion');
    assert.equal((await valores(lab))[0], '10 %');
    await mover(lab, 'Brecha inicial', 4);
    assert.deepEqual(await valores(lab), ['5 %', '3.8 mm']);
    await page.click('#tema-back');
    lab = await abrirEjercicio('bases-tejidos');
    await mover(lab, 'Tiempo', 60);
    assert.deepEqual(await valores(lab), ['143 % del inicio', 'Fluencia']);
    await lab.locator('[data-modo="1"]').click();
    assert.deepEqual(await valores(lab), ['57 % del inicio', 'Relajación']);
    await lab.locator('.lab-reset').click();
    assert.equal((await valores(lab))[1], 'Fluencia');
    await page.click('#tema-back');
    lab = await abrirEjercicio('evaluacion-radiologia-fracturas', 'R1-2');
    assert.deepEqual(await valores(lab), ['25 %', '0°']);
    await mover(lab, 'Traslación', 10);
    await mover(lab, 'Angulación', 15);
    assert.deepEqual(await valores(lab), ['50 %', '15°']);
    await lab.locator('.lab-reset').click();
    assert.deepEqual(await valores(lab), ['25 %', '0°']);
    await page.click('#tema-back');
    await page.setViewportSize({ width: 320, height: 650 });
    await page.click('#temario-list [data-slug="evaluacion-imagen-musculoesqueletica"]');
    const pares = page.locator('.par-estudio');
    assert.equal(await pares.count(), 6);
    for (const [i, archivo] of [[0, 'tc'], [2, 'dp'], [4, 'eco-corto']]) {
      const par = pares.nth(i);
      await par.locator('button[data-vista="1"]').click();
      assert.equal(await par.locator('button[aria-pressed="true"]').getAttribute('data-vista'), '1');
      const foto = par.locator('.foto-estudio:visible');
      assert.equal(await foto.locator('img').getAttribute('src'), './galeria/evaluacion-img-' + archivo + '.jpg');
      assert(await foto.locator('img').evaluate(async img => { await img.decode(); return img.naturalWidth > 80; }));
      const enlace = await foto.locator('.reader-credit a').first().getAttribute('href');
      await par.evaluate(el => el.scrollIntoView({block:'start'}));
      await screen('par-' + archivo);
      await foto.locator('[data-ampliar]').click();
      assert.equal(await page.locator('#visor-caption a').first().getAttribute('href'), enlace);
      await page.locator('#visor-imagen').evaluate(img => img.decode());
      assert((await page.locator('#visor-imagen').boundingBox()).height <= 420);
      await page.click('#visor-mas');
      await screen('visor-' + archivo);
      await page.click('#visor-cerrar');
      await par.locator('button[data-vista="0"]').click();
      assert.notEqual(await foto.locator('.reader-credit a').first().getAttribute('href'), enlace);
    }
    await page.click('#tema-back');
    for (const [slug, grupo, respuestas] of [
      ['bases-miembro-superior','R1-1',[2,0,1]], ['bases-miembro-inferior','R1-1',[1,0,2]],
      ['evaluacion-historia-ortopedica','R1-2',[1,0,3,2]], ['evaluacion-exploracion-regional','R1-2',[2,0,1]],
      ['evaluacion-imagen-musculoesqueletica','R1-2',[2,0,1]], ['evaluacion-valoracion-preoperatoria','R1-2',[0,2,1]],
      ['trauma-compartimental','R1-4',[1,0]], ['trauma-embolia-vascular','R1-4',[1,2]]
    ]) {
      lab = await abrirEjercicio(slug, grupo);
      for (const i of respuestas) {
        await lab.locator('.lab-choice button').nth((i+1)%3).click();
        assert.match(await lab.locator('.lab-fb').textContent(), /^La respuesta es/);
        await lab.locator('.lab-choice button').nth(i).click();
        assert.match(await lab.locator('.lab-fb').textContent(), /^Correcto/);
        await lab.locator('.lab-next').click();
      }
      assert.equal(await lab.locator('.lab-fb').textContent(), '');
      assert.equal(await lab.locator('.lab-next').isVisible(), false);
      await page.click('#tema-back');
    }
    await bloque('banco');
    assert.equal(await page.locator('#temario-list .topic').count(), 20);
    await page.locator('#temario-list .topic').first().click();
    await page.setViewportSize({ width: 320, height: 650 });
    await screen('lectura-banco');
    await page.reload();
    await page.waitForSelector('#tab-temario.active #temario-list .topic');
    await page.locator('#temario-list .topic').first().click();
    assert.equal(await size(), 28);
    assert.deepEqual(errors, []);
    console.log('Galería offline, filtros, índice, zoom, cinco anchos, temas y reanudación verificados');
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });
