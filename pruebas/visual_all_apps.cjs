// Auditoría visual y responsiva Playwright del Hub + 21 apps (1440x900 y 390x844, oscuro y claro).
// Uso: node pruebas/visual_all_apps.cjs [dir-capturas]
const fs = require('node:fs');
const path = require('node:path');
const { launch } = require('./_pw.cjs');

const BASE = process.env.BASE || 'http://localhost:8111';
const CAP_DIR = process.argv[2] ? path.resolve(process.argv[2]) : null;
if (CAP_DIR) fs.mkdirSync(CAP_DIR, { recursive: true });

const TARGETS = [
  { id: 'hub', url: '/', kind: 'hub' },
  { id: 'mg', url: '/apps/mg/', kind: 'bottom-nav' },
  { id: 'cx', url: '/apps/cx/', kind: 'bottom-nav' },
  { id: 'gyo', url: '/apps/gyo/', kind: 'bottom-nav' },
  { id: 'mi', url: '/apps/mi/', kind: 'bottom-nav' },
  { id: 'pedi', url: '/apps/pedi/', kind: 'bottom-nav' },
  { id: 'psiq', url: '/apps/psiq/', kind: 'bottom-nav' },
  { id: 'urg', url: '/apps/urg/', kind: 'bottom-nav' },
  { id: 'anest', url: '/apps/anest/', kind: 'bottom-nav' },
  { id: 'geri', url: '/apps/geri/', kind: 'bottom-nav' },
  { id: 'ritmo', url: '/apps/ritmo/', kind: 'custom' },
  { id: 'orl', url: '/apps/orl/', kind: 'bottom-nav' },
  { id: 'oftalmo', url: '/apps/oftalmo/', kind: 'bottom-nav' },
  { id: 'radio', url: '/apps/radio/', kind: 'bottom-nav' },
  { id: 'derma', url: '/apps/derma/', kind: 'bottom-nav' },
  { id: 'uci', url: '/apps/uci/', kind: 'bottom-nav' },
  { id: 'receta', url: '/apps/receta/', kind: 'receta' },
  { id: 'tyo', url: '/apps/tyo/', kind: 'bottom-nav' },
  { id: 'study', url: '/apps/study/', kind: 'bottom-nav' },
  { id: 'enarm', url: '/apps/enarm/', kind: 'bottom-nav' },
  { id: 'usmle', url: '/apps/usmle/', kind: 'bottom-nav' },
  { id: 'mir', url: '/apps/mir/', kind: 'bottom-nav' },
];

const SHOTS = new Set([
  'hub:desktop:dark', 'hub:mobile:light',
  'mg:desktop:dark', 'mg:desktop:light',
  'anest:desktop:dark', 'urg:desktop:dark',
  'psiq:desktop:dark', 'geri:desktop:dark',
  'tyo:desktop:dark', 'receta:desktop:dark',
  'ritmo:desktop:dark', 'derma:mobile:dark',
  'study:desktop:dark', 'study:desktop:light', 'study:mobile:dark',
  'enarm:desktop:dark', 'enarm:mobile:dark',
  'usmle:desktop:dark', 'mir:desktop:dark',
]);

(async () => {
  const browser = await launch();
  let pass = 0, fail = 0;
  try {
    if (CAP_DIR) {
      const logoCtx = await browser.newContext({ viewport: { width: 560, height: 560 } });
      const lp = await logoCtx.newPage();
      await lp.setContent(`
        <html><body style="margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;gap:24px;background:#0b0b0c;">
          <img src="${BASE}/icon.svg" width="240" height="240" style="border-radius:52px" />
          <img src="${BASE}/icon.svg" width="64" height="64" style="border-radius:16px" />
          <img src="${BASE}/icon.svg" width="38" height="38" style="border-radius:10px" />
        </body></html>`);
      await lp.waitForTimeout(300);
      await lp.screenshot({ path: path.join(CAP_DIR, 'all-logo.png') });
      await logoCtx.close();
    }

    for (const target of TARGETS) {
      for (const vp of [
        { name: 'desktop', width: 1440, height: 900 },
        { name: 'mobile', width: 390, height: 844 },
      ]) {
        for (const theme of ['dark', 'light']) {
          const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, serviceWorkers: 'block' });
          await ctx.addInitScript((t) => {
            localStorage.setItem('ra_v1_theme', t);
            localStorage.setItem('anest_theme', t);
            localStorage.setItem('tyo_theme_v2', t);
          }, theme);
          const page = await ctx.newPage();
          const errs = [];
          page.on('pageerror', (e) => errs.push(e.message));
          await page.goto(BASE + target.url, { waitUntil: 'networkidle' });
          await page.evaluate(() => document.fonts.ready);
          await page.waitForTimeout(250);

          const m = await page.evaluate((kind) => {
            const doc = document.documentElement;
            const nav = document.querySelector('.bottom-nav, .nav-bar');
            const card = Array.from(document.querySelectorAll('.card')).find((el) => el.getBoundingClientRect().width > 0);
            const navRect = nav ? nav.getBoundingClientRect() : null;
            const navCs = nav ? getComputedStyle(nav) : null;
            const cardRect = card ? card.getBoundingClientRect() : null;
            const dg = document.querySelector('.desk-grid');
            const dgW = dg ? Math.round(dg.getBoundingClientRect().width) : 0;
            const fonts = Array.from(document.fonts).filter((f) => f.status === 'loaded').map((f) => f.family);
            const hasFonts = fonts.some((x) => /Crimson Pro/i.test(x)) && fonts.some((x) => /Commissioner/i.test(x));
            return {
              overflow: doc.scrollWidth > doc.clientWidth,
              scrollW: doc.scrollWidth,
              clientW: doc.clientWidth,
              padL: parseFloat(getComputedStyle(document.body).paddingLeft) || 0,
              navW: navRect ? Math.round(navRect.width) : 0,
              navRadius: navCs ? parseFloat(navCs.borderTopLeftRadius) : 0,
              navBottom: navCs ? parseFloat(navCs.bottom) : 0,
              cardW: cardRect ? Math.round(cardRect.width) : 0,
              dgW,
              hasFonts,
              kind,
            };
          }, target.kind);

          let okCase = !m.overflow && errs.length === 0 && m.hasFonts;
          if (target.kind === 'bottom-nav' && vp.name === 'desktop') {
            okCase = okCase && m.padL >= 240 && m.navW >= 200 && m.navW <= 230 && m.navRadius >= 24 && m.navBottom >= 10;
            if (m.dgW > 0) okCase = okCase && m.dgW >= 950;
            else if (m.cardW > 0) okCase = okCase && m.cardW >= 700;
          }

          if (okCase) pass++;
          else {
            fail++;
            console.log(`FAIL ${target.id} [${vp.name}/${theme}]:`, JSON.stringify(m), errs);
          }

          if (CAP_DIR && SHOTS.has(`${target.id}:${vp.name}:${theme}`)) {
            const shotName = `all-${target.id}-${vp.name === 'desktop' ? 'desk' : 'mob'}-${theme}.png`;
            await page.screenshot({ path: path.join(CAP_DIR, shotName) });
          }

          await ctx.close();
        }
      }
      console.log(`OK ${target.id.padEnd(8)} verified 4/4`);
    }
    console.log(`\nVisual Audit Resumen: ${pass} bien · ${fail} con falla (total ${TARGETS.length * 4})`);
    if (fail > 0) process.exitCode = 1;
  } finally {
    await browser.close();
  }
})();
