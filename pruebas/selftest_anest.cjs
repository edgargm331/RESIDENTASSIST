const { launch } = require('./_pw.cjs');
(async () => { const b = await launch(); let bad = 0;
  for (const theme of ['dark', 'light']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
    await ctx.addInitScript((t) => { try { localStorage.setItem('ra_v1_theme', t); } catch (e) {} }, theme);
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto('http://localhost:8111/apps/anest/'); await p.waitForTimeout(800);
    await p.click('.nav-btn[data-tab="tab-guardia"]'); await p.click('[data-gview="tests"]');
    let txt = ''; for (let i = 0; i < 40 && !/\(\d+\/\d+\)/.test(txt); i++) { await p.waitForTimeout(500); txt = await p.evaluate(() => (document.querySelector('#tab-guardia') || document.body).innerText.slice(0, 4000)); }
    const m = txt.match(/Determinístico \((\d+)\/(\d+)\)/); const ok = m && m[1] === m[2] && !errs.length; if (!ok) { bad++; const f = txt.match(/❌[^\n]*/g); console.log(f && f.slice(0, 5)); }
    console.log(ok ? '✅' : '❌', theme, m && m[0], errs.join('|')); await ctx.close(); }
  await b.close(); process.exit(bad ? 1 : 0); })();
