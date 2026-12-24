// NODE_PATH con Playwright y CHROME_PATH con soporte H.264. BASE apunta a la raíz del sitio local.
const { launch } = require('./_pw.cjs');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const base = process.env.BASE || 'http://localhost:8111';

(async () => {
  const browser = await launch();
  try {
    const ctx = await browser.newContext({ viewport: { width: 375, height: 812 } });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.setDefaultTimeout(12000);
    await page.goto(base + '/apps/study/');
    await page.waitForSelector('#tab-temario.active #temario-list .topic');
    await page.waitForFunction(() => !!navigator.serviceWorker.controller, null, { timeout: 60000 });
    await page.waitForFunction(() => document.documentElement.dataset.sinInternet === 'listo', null, { timeout: 300000 }); // lecciones guardadas por partes (v1.36)
    const tests = await page.evaluate(() => window.STUDY_SELF_TEST_RUN());
    assert.deepEqual(tests.filter(x => !x.pass), []);
    console.log('Autodiagnóstico e integridad', tests.length);
    const offlineSamples = ['bases-consolidacion', 'trauma-politrauma', 'r2-sup-humero-escapula', 'r2-col-metodologia-tesis', 'r3-pel-anillo-urgencia', 'r3-ges-bioetica-comunicacion', 'r4-rev-artroplastia-dolorosa', 'r4-lid-certificacion-bienestar'];
    for (const sl of offlineSamples) {
      await page.evaluate(s => fetch('./galeria/' + s + '.mp4').then(r => r.arrayBuffer()), sl);
    }
    await ctx.setOffline(true);
    await page.reload();
    await page.click('.nav-btn[data-tab="temario"]');
    await page.waitForSelector('#temario-list .topic');
    assert.equal(await page.locator('#temario-list .topic').count(), 160);
    const batch = page.waitForEvent('download');
    await page.click('#anki-lote');
    const batchPath = await (await batch).path();
    assert.equal(fs.readFileSync(batchPath, 'utf8').trim().split('\n').length, 1683);
    const groupDownload = page.waitForEvent('download');
    await page.click('details.acciones-bloque:has([data-anki-bloque="R1-4"]) summary');
    await page.click('[data-anki-bloque="R1-4"]');
    const groupFile = await groupDownload;
    const cards = fs.readFileSync(await groupFile.path(), 'utf8').trim().split('\n').slice(3);
    assert.equal(cards.length, 60);
    assert(cards.every(line => line.includes('::R1::trauma-')));
    await page.click('[data-practicar-bloque="R1-4"]');
    const pool = await page.evaluate(() => JSON.parse(localStorage.getItem('ra_v1_study_sesion')).items);
    assert.equal(pool.length, 40);
    assert.equal(new Set(pool.map(([slug, id]) => slug + ':' + id)).size, 40);
    assert(pool.every(([slug]) => slug.startsWith('trauma-')));
    await page.locator('#practica-body [data-op]').first().click();
    assert.equal(await page.locator('#practica-body .opt-e').count(), 4);
    await page.click('#practica-body [data-salir]');
    await page.click('.nav-btn[data-tab="inicio"]');
    await page.click('[data-reanudar]');
    assert.match(await page.locator('#practica-body').innerText(), /Pregunta 2 de 40/);
    await page.click('#practica-body [data-salir]');
    await page.click('.nav-btn[data-tab="inicio"]');
    console.log('Bloque 4, descarga, mezcla y reanudación correctas');
    await page.click('#abrir-atlas');
    assert.equal(await page.locator('.atlas-block article').count(), 140);
    await page.click('[data-anio="R2"]');
    assert.equal(await page.locator('.atlas-block article').count(), 35);
    await page.click('[data-anio="R3"]');
    assert.equal(await page.locator('.atlas-block article').count(), 35);
    await page.click('[data-anio="R4"]');
    assert.equal(await page.locator('.atlas-block article').count(), 35);
    await page.click('[data-anio="R1"]');
    await page.fill('#temario-q', 'biologia osea');
    assert.equal(await page.locator('.atlas-block article').count(), 1);
    await page.click('#temario-list [data-slug="bases-consolidacion"]');
    const download = page.waitForEvent('download');
    await page.click('#anki-export');
    const rows = fs.readFileSync(await (await download).path(), 'utf8').trim().split('\n');
    assert.equal(rows.length, 15);
    assert(rows.slice(3).every(row => row.split('\t').length === 3 && row.endsWith('::educativo')));
    console.log('Filtros y descarga Anki correctos');
    const allLessons = [
      ...[1, 2, 3, 4, 5, 6, 7].flatMap(n => require('../apps/study/galeria/tyo-r1-b' + n + '.json')),
      ...[1, 2, 3, 4, 5, 6, 7].flatMap(n => require('../apps/study/galeria/tyo-r2-b' + n + '.json')),
      ...[1, 2, 3, 4, 5, 6, 7].flatMap(n => require('../apps/study/galeria/tyo-r3-b' + n + '.json')),
      ...[1, 2, 3, 4, 5, 6, 7].flatMap(n => require('../apps/study/galeria/tyo-r4-b' + n + '.json')),
    ];
    const checkLessonVideo = async (lesson, firstOpen) => {
      if (!firstOpen) {
        await page.click('#tema-back');
        await page.fill('#temario-q', '');
        const qf = page.locator('#quitar-filtro');
        if (await qf.isVisible()) await qf.click();
        await page.click('#temario-list [data-slug="' + lesson.slug + '"]');
      }
      assert((await page.locator('#tema-body .guides a').count()) === lesson.guias.length);
      await page.click('.atlas-lesson summary');
      await page.evaluate(() => document.querySelector('video').play());
      await page.waitForFunction(() => {
        const v = document.querySelector('video');
        return v.currentTime > 0 && v.textTracks[0].cues?.length > 10;
      });
      const info = await page.evaluate(() => {
        const v = document.querySelector('video');
        v.currentTime = 60;
        return [v.duration, v.videoWidth, document.documentElement.scrollWidth, document.querySelector('.atlas-lesson img').naturalWidth];
      });
      assert(info[0] >= 600 && [1280, 1920].includes(info[1]) && info[2] <= 375 && info[3] > 0, JSON.stringify(info));
      await page.waitForFunction(() => document.querySelector('video').currentTime > 60.1);
      await page.click('.atlas-lesson summary');
      await page.waitForFunction(() => document.querySelector('video').paused);
      return info[0];
    };
    const bySlug = Object.fromEntries(allLessons.map(l => [l.slug, l]));
    for (const [i, sl] of offlineSamples.entries()) {
      const dur = await checkLessonVideo(bySlug[sl], i === 0);
      console.log('Video sin conexión verificado', sl, dur);
    }
    await ctx.setOffline(false);
    let checked = offlineSamples.length;
    for (const lesson of allLessons) {
      if (offlineSamples.includes(lesson.slug)) continue;
      if (checked % 5 === 0) await page.evaluate(() => caches.delete('study-videos-v1'));
      await page.evaluate(s => fetch('./galeria/' + s + '.mp4').then(r => r.arrayBuffer()), lesson.slug);
      const dur = await checkLessonVideo(lesson, false);
      checked++;
      console.log('Video HD verificado (' + checked + '/' + allLessons.length + ')', lesson.slug, dur);
    }
    await ctx.setOffline(true);
    await page.click('[data-modo="preguntas"]');
    await page.locator('#tema-body [data-op]').first().click();
    assert.equal(await page.locator('#tema-body .opt-e').count(), 4);
    await page.click('#tema-body [data-salir]');
    for (const slug of ['trauma-expuestas', 'fracturas-expuestas']) {
      await page.goto(base + '/apps/study/#mod=tyo&tema=' + slug);
      await page.waitForSelector('.atlas-nota');
      assert.match(await page.locator('.atlas-nota').innerText(), /cinco años o más/);
      assert.equal(await page.locator('.atlas-nota a').getAttribute('href'), 'https://www.cdc.gov/tetanus/hcp/clinical-guidance/');
    }
    await page.goto(base + '/apps/study/#mod=tyo&tema=bases-tejidos');
    await page.waitForSelector('.atlas-nota', { state: 'detached' });
    await page.waitForSelector('#atlas-video', { state: 'attached' });
    await page.click('[data-modo="caso"]');
    for (const n of [0, 1]) {
      await page.click('[data-cop="' + n + '"]');
      await page.click('[data-caso="seguir"]');
    }
    await page.waitForSelector('[data-caso="reiniciar"]');
    await page.reload();
    await page.click('[data-modo="tarjetas"]');
    await page.click('[data-card="ver"]');
    await page.click('[data-q="4"]');
    await page.setViewportSize({ width: 1280, height: 800 });
    await page.goto(base + '/apps/study/#mod=mi');
    await page.waitForSelector('#tab-temario.active');
    await page.click('#filtros-toggle');
    await page.click('[data-vista="compendio"]');
    await page.fill('#temario-q', 'hiperglucemicas');
    await page.click('#temario-list [data-slug="cetoacidosis-diabetica"]');
    assert.equal(await page.locator('#atlas-video').count(), 0);
    await page.click('#tema-back');
    await page.click('#btn-modulo');
    await page.click('[data-pick-mod="mg"]');
    await page.waitForFunction(() => document.querySelector('#mod-chip').textContent === 'MG');
    await page.waitForSelector('#tab-temario.active');
    await page.click('.nav-btn[data-tab="temario"]');
    assert.equal(await page.locator('#atlas-tabs').isVisible(), false);
    assert.deepEqual(errors, []);
    console.log('Preguntas, caso, tarjetas, cambios de módulo y enlaces correctos');
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
