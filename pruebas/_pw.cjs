// Carga Playwright y Chrome de forma portátil: npm i -D playwright && npx playwright install chromium
let pw;
try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
const fs = require('fs');
const chrome = process.env.CHROME_PATH || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined);
module.exports = { launch: () => pw.chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] }) };
