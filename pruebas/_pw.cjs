// Carga Playwright de forma portátil: npm i -D playwright && npx playwright install chromium webkit
// RA_BROWSER=webkit corre las mismas pruebas con el motor de Safari (el del iPhone); por defecto, Chromium.
let pw;
try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
const fs = require('fs');
const motor = String(process.env.RA_BROWSER || 'chromium').toLowerCase();
const chrome = process.env.CHROME_PATH || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined);
function launch() {
  if (motor === 'webkit') return pw.webkit.launch();
  if (motor === 'firefox') return pw.firefox.launch();
  return pw.chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] });
}
module.exports = { launch, motor };
