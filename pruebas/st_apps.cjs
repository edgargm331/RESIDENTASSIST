// Autodiagnóstico de cada app en tema oscuro y claro.
// Uso: node pruebas/st_apps.cjs http://localhost:8111/apps/{id}/ mg cx gyo mi pedi psiq urg geri anest tyo
// RA_BROWSER=webkit lo corre con el motor de Safari (espera hasta 2 min por app: el cifrado del Recetario es lento ahí).
// ST_ESPERA_S=<segundos> cambia la espera máxima del resultado (por defecto 10 s en Chromium, 120 s en WebKit).
const { launch, motor } = require('./_pw.cjs');
const VUELTAS = Math.round((Number(process.env.ST_ESPERA_S) || (motor === 'webkit' ? 120 : 10)) * 4);
(async () => {
  const [base, ...ids] = process.argv.slice(2);
  if (!base || !ids.length) { console.log('Uso: node pruebas/st_apps.cjs <url con {id}> <ids…>'); process.exit(2); }
  const b = await launch(); let malos = 0;
  for (const id of ids) {
    for (const tema of ['dark', 'light']) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', (e) => errs.push(e.message));
      await p.goto(base.replace('{id}', id)); await p.waitForTimeout(700);
      if (tema === 'light') { await p.evaluate(() => { try { localStorage.setItem('ra_v1_theme', 'light'); localStorage.setItem('anest_theme', 'light'); } catch (_) {} }); await p.reload(); await p.waitForTimeout(600); }
      const r = await p.evaluate(async (vueltas) => {
        if (typeof window.ANEST_SELF_TEST === 'function') { const x = await window.ANEST_SELF_TEST(); return { txt: x.filter((t) => t.pass).length + '/' + x.length, fails: x.filter((t) => !t.pass).map((t) => t.name) }; }
        const btn = document.getElementById('btn-run-selftest') || document.getElementById('btn-run-tests') || document.querySelector('[id*="selftest"][id^="btn"]');
        if (!btn) return { txt: 'SIN BOTÓN DE PRUEBAS', fails: [] };
        btn.click(); await new Promise((r) => setTimeout(r, 1800));
        for (let i = 0; i < vueltas && !/\d+\s*\/\s*\d+/.test(((document.getElementById('selftest-summary') || {}).textContent || '') + ((document.getElementById('selftest-output') || {}).textContent || '')); i++) await new Promise((r) => setTimeout(r, 250));
        const s = document.getElementById('selftest-summary');
        const o = (s && s.textContent.trim()) ? s : (document.getElementById('selftest-output') || document.querySelector('[id*="selftest"][id*="out"], [id*="selftest-result"]'));
        const txt = o ? o.textContent.replace(/\s+/g, ' ').trim() : 'SIN SALIDA';
        let fails = [...document.querySelectorAll('.test-row.fail, .fail')].map((e) => e.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 6);
        if (!fails.length) { const all = [document.getElementById('selftest-output'), s].filter(Boolean).map((e) => e.textContent).join(' '); fails = (all.match(/(?:❌|✗|FALLO|Fallos:)[^✅✓❌✗]{3,160}/g) || []).map((x) => x.replace(/\s+/g, ' ').trim()).slice(0, 6); }
        return { txt: (txt.match(/\d+\s*\/\s*\d+/) || [txt.slice(0, 80)])[0].replace(/\s/g, ''), fails };
      }, VUELTAS);
      const [a, n] = r.txt.split('/').map(Number);
      if (!(a && a === n) || errs.length) malos++;
      console.log(`${id} [${tema}] ${r.txt}${r.fails.length ? ' · fallas: ' + r.fails.join(' | ') : ''} · errores JS: ${errs.join(' ; ') || 'ninguno'}`);
      await ctx.close();
    }
  }
  await b.close(); process.exit(malos ? 1 : 0);
})();
