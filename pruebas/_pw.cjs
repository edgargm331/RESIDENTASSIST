// Carga Playwright de forma portátil: npm i -D playwright && npx playwright install chromium webkit
// RA_BROWSER=webkit corre las mismas pruebas con el motor de Safari (el del iPhone); por defecto, Chromium.
let pw;
try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
const fs = require('fs');
const motor = String(process.env.RA_BROWSER || 'chromium').toLowerCase();
const chrome = process.env.CHROME_PATH || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined);
// La página principal del Recetario (v1.68) tiene su propia prueba, e2e_principal.cjs. Las demás recorren la vista clásica, que sigue disponible
// («Más» → «Quién soy» → «Usar la vista clásica»); launch({ principal: true }) deja todo como lo ve un médico que entra por primera vez.
/* Y en la portada, el Hub completo con cuenta de prueba: la puerta de acceso obligatoria (primera visita sin cuenta) la recorre e2e_principal.cjs */
const CLASICA = () => { try {
  const p = location.pathname;
  if (/^\/(index\.html)?$/.test(p)) sessionStorage.setItem('ra_v1_hub_apps', '1');
  if (!/^\/(inicio|acceso|citas|diagnostico|las5|r1|sin-senal)\//.test(p) && !localStorage.getItem('ra_v1_cuenta_activa') && !localStorage.getItem('ra_v1_receta_boveda')) {
    localStorage.setItem('ra_v1_cuenta_activa', JSON.stringify({ email: 'prueba@residentassist.app', provider: 'local', ts: 1 }));
  }
  if (/\/apps\/receta\//.test(p) && localStorage.getItem('ra_v1_principal') === null) localStorage.setItem('ra_v1_principal', '0');
} catch (_) {} };
async function launch({ principal = false } = {}) {
  const b = await (motor === 'webkit' ? pw.webkit.launch() : motor === 'firefox' ? pw.firefox.launch() : pw.chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] }));
  if (principal) return b;
  const nuevo = b.newContext.bind(b);
  b.newContext = async (op) => { const c = await nuevo(op); await c.addInitScript(CLASICA); return c; };
  b.newPage = async (op) => { const c = await b.newContext(op), p = await c.newPage(); p.once('close', () => c.close().catch(() => {})); return p; };
  return b;
}
module.exports = { launch, motor };
