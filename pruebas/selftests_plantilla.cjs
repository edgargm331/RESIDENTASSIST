const { launch } = require('./_pw.cjs');
const apps = (process.env.APPS || 'mg,mi,cx,gyo,pedi,orl,oftalmo,derma,uci,psiq,urg,geri').split(',');
(async () => {
  const b = await launch(); let bad = 0;
  for (const theme of ['dark', 'light']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
    await ctx.addInitScript((t) => { try { localStorage.setItem('ra_v1_theme', t); } catch (e) {} }, theme);
    for (const a of apps) {
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
      await p.goto('http://localhost:8111/apps/' + a + '/'); await p.waitForTimeout(700);
      const btn = await p.evaluate(() => { const e = document.getElementById('btn-run-selftest') || document.getElementById('btn-run-tests'); if (!e) return null; e.click(); return e.id; });
      let txt = '';
      for (let i = 0; i < 40 && !/\d+\s*\/\s*\d+/.test(txt); i++) { await p.waitForTimeout(500); txt = await p.evaluate(() => { const o = document.getElementById('selftest-output') || document.getElementById('selftest-summary'); const s = document.getElementById('selftest-summary'); return ((s && s.textContent) || '') + ' ' + ((o && o.textContent) || '').slice(0, 300); }); }
      const m = txt.match(/(\d+)\s*\/\s*(\d+)/); const okk = m && m[1] === m[2] && errs.length === 0 && !/FALLO|Fallos/.test(txt);
      if (!okk) bad++;
      const vv = await p.evaluate(() => document.documentElement.style.getPropertyValue('--ra-vvh'));
      console.log((okk ? '✅' : '❌'), theme, a, m ? m[0] : txt.slice(0, 120), 'vvh=' + vv, errs.join('|'));
      await p.close();
    }
    await ctx.close();
  }
  console.log('fallas:', bad); await b.close();
})();
