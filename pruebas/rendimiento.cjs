// Presupuesto de velocidad y peso: primera carga del Hub, las 21 apps y las páginas públicas en un celular simulado
// (390 px, red 4G lenta de 1.6 Mbps con 150 ms de latencia y procesador 4 veces más lento, como Lighthouse móvil).
// Mide lo que baja la primera vez (KB), cuándo aparece lo principal en pantalla (LCP) y cuánto se traba el teléfono
// (tiempo bloqueado, TBT). Después de la primera visita las apps abren desde la caché sin internet.
// Compara contra pruebas/fixtures/rendimiento-presupuesto.json y falla si algo se pasa del presupuesto.
// Uso:
//   python -m http.server 8111            (en la raíz del repo)
//   node pruebas/rendimiento.cjs                 -> compara con el presupuesto
//   node pruebas/rendimiento.cjs --actualizar    -> fija el presupuesto en lo actual + 25 % (después de una mejora real)
//   BASE=http://localhost:8111   SOLO=hub,mg   (opcionales). Solo Chromium (usa el protocolo de Chrome para simular la red).
const fs = require('fs');
const path = require('path');
const { launch, motor } = require('./_pw.cjs');

const BASE = (process.env.BASE || 'http://localhost:8111').replace(/\/$/, '');
const PRESUPUESTO = path.join(__dirname, 'fixtures', 'rendimiento-presupuesto.json');
const APPS = ['mg', 'gyo', 'mi', 'pedi', 'cx', 'psiq', 'urg', 'geri', 'orl', 'oftalmo', 'radio', 'derma', 'uci', 'receta', 'anest', 'ritmo', 'study', 'enarm', 'usmle', 'mir', 'tyo'];
let PAGINAS = [['hub', '/'], ['inicio', '/inicio/'], ['diagnostico', '/diagnostico/'], ['acceso', '/acceso/'], ['citas', '/citas/'], ...APPS.map((id) => [id, `/apps/${id}/`])];
if (process.env.SOLO) { const s = new Set(process.env.SOLO.split(',')); PAGINAS = PAGINAS.filter(([id]) => s.has(id)); }
const HOLGURA = 1.25;

(async () => {
  if (motor !== 'chromium') { console.log('rendimiento.cjs solo corre con Chromium (RA_BROWSER sin definir).'); process.exit(2); }
  const actualizar = process.argv.includes('--actualizar');
  const pres = fs.existsSync(PRESUPUESTO) ? JSON.parse(fs.readFileSync(PRESUPUESTO, 'utf8')) : { paginas: {} };
  const browser = await launch();
  const medidas = {};
  let fuera = 0;
  console.log('página        KB 1.ª carga   LCP (ms)   bloqueado (ms)');
  for (const [id, ruta] of PAGINAS) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
    const page = await ctx.newPage();
    const cdp = await ctx.newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: (1.6 * 1024 * 1024) / 8, uploadThroughput: (750 * 1024) / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    let bytes = 0;
    cdp.on('Network.loadingFinished', (e) => { bytes += e.encodedDataLength || 0; });
    await page.addInitScript(() => {
      window.__lcp = 0; window.__tbt = 0;
      try { new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__lcp = Math.max(window.__lcp, e.startTime); }).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (_) {}
      try { new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__tbt += Math.max(0, e.duration - 50); }).observe({ type: 'longtask', buffered: true }); } catch (_) {}
    });
    try {
      await page.goto(BASE + ruta, { waitUntil: 'load', timeout: 120000 });
      await page.waitForTimeout(2500);
      const r = await page.evaluate(() => ({ lcp: Math.round(window.__lcp), tbt: Math.round(window.__tbt) }));
      const m = { kb: Math.round(bytes / 1024), lcpMs: r.lcp, tbtMs: r.tbt };
      medidas[id] = m;
      const p = (pres.paginas || {})[id];
      const pasa = [];
      if (p) {
        if (m.kb > p.kb) pasa.push(`peso ${m.kb}>${p.kb} KB`);
        if (m.lcpMs > p.lcpMs) pasa.push(`LCP ${m.lcpMs}>${p.lcpMs} ms`);
        if (m.tbtMs > p.tbtMs) pasa.push(`bloqueo ${m.tbtMs}>${p.tbtMs} ms`);
      }
      if (pasa.length) fuera++;
      console.log(`${id.padEnd(12)} ${String(m.kb).padStart(10)} ${String(m.lcpMs).padStart(10)} ${String(m.tbtMs).padStart(12)}${pasa.length ? '   SE PASA: ' + pasa.join(', ') : ''}`);
    } catch (e) {
      console.log(`${id.padEnd(12)} NO ABRIÓ: ${e.message.split('\n')[0]}`);
      fuera++;
    }
    await ctx.close();
  }
  await browser.close();
  if (actualizar) {
    const paginas = { ...(pres.paginas || {}) };
    for (const [id, m] of Object.entries(medidas)) {
      paginas[id] = { kb: Math.ceil(m.kb * HOLGURA), lcpMs: Math.ceil((m.lcpMs * HOLGURA) / 100) * 100, tbtMs: Math.ceil((Math.max(m.tbtMs, 200) * HOLGURA) / 100) * 100 };
    }
    fs.writeFileSync(PRESUPUESTO, JSON.stringify({ _nota: 'Presupuesto de pruebas/rendimiento.cjs: medición del día + 25 %. Celular simulado: 390 px, 1.6 Mbps, 150 ms, CPU 4x. Solo se sube con una razón escrita en el commit.', fecha: new Date().toISOString().slice(0, 10), medido: { ...(pres.medido || {}), ...medidas }, paginas }, null, 2) + '\n'); // con SOLO= conserva lo medido de las demás páginas
    console.log(`Presupuesto guardado en ${path.relative(process.cwd(), PRESUPUESTO)}.`);
    process.exit(0);
  }
  console.log(fuera ? `\n${fuera} página(s) se pasan del presupuesto.` : '\nTodas dentro del presupuesto.');
  process.exit(fuera ? 1 : 0);
})();
