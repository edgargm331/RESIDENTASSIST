// Accesibilidad básica del Hub, las 21 apps y las páginas públicas, a 390 px, sin librerías externas.
// Revisa lo que está en pantalla al abrir: idioma, zoom permitido, botones y enlaces sin nombre para lector de pantalla,
// campos sin etiqueta, imágenes sin alt, ids repetidos y diálogos sin nombre.
// Desde el lote 2 (20 dic 2026) también cuenta los campos sin etiqueta que ya están en la página pero NO se ven al abrir
// (otras pestañas, hojas y modales): camposOcultosSinEtiqueta. No cuenta lo que está oculto a propósito para el lector
// (dentro de aria-hidden="true" y fuera del teclado, p. ej. el selector detrás de los botones M/F) ni un campo de archivo
// escondido por sí mismo, que se abre con su botón visible (y ese botón sí se revisa). Desde el lote 3 (22 dic 2026) una
// etiqueta vacía o un puro símbolo («◀») ya no cuentan como nombre.
// Compara contra pruebas/fixtures/accesibilidad-linea-base.json y falla si algo EMPEORA (las mejoras se celebran).
// Uso:
//   python -m http.server 8111            (en la raíz del repo)
//   node pruebas/accesibilidad.cjs                  -> compara con la línea base
//   node pruebas/accesibilidad.cjs --actualizar     -> guarda la línea base actual (después de corregir algo)
//   BASE=http://localhost:8111  RA_BROWSER=webkit   (opcionales)
const fs = require('fs');
const path = require('path');
const { launch, motor } = require('./_pw.cjs');

const BASE = (process.env.BASE || 'http://localhost:8111').replace(/\/$/, '');
const LINEA_BASE = path.join(__dirname, 'fixtures', 'accesibilidad-linea-base.json');
const APPS = ['mg', 'gyo', 'mi', 'pedi', 'cx', 'psiq', 'urg', 'geri', 'orl', 'oftalmo', 'radio', 'derma', 'uci', 'receta', 'anest', 'ritmo', 'study', 'enarm', 'usmle', 'mir', 'tyo'];
const PAGINAS = [['hub', '/'], ['inicio', '/inicio/'], ['diagnostico', '/diagnostico/'], ['acceso', '/acceso/'], ['citas', '/citas/'], ...APPS.map((id) => [id, `/apps/${id}/`])];
const METRICAS = ['sinLang', 'zoomBloqueado', 'controlesSinNombre', 'camposSinEtiqueta', 'camposOcultosSinEtiqueta', 'imagenesSinAlt', 'idsDuplicados', 'dialogosSinNombre'];

function auditar() {
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const textoDe = (ids) => ids.split(/\s+/).map((id) => (document.getElementById(id) || {}).textContent || '').join(' ').trim();
  const nombre = (el) => {
    const a = el.getAttribute('aria-label');
    if (a && a.trim()) return a.trim();
    const by = el.getAttribute('aria-labelledby');
    if (by && textoDe(by)) return textoDe(by);
    const t = (el.innerText || el.textContent || '').trim();
    if (t) return t;
    const img = el.querySelector('img[alt]');
    if (img && img.alt.trim()) return img.alt.trim();
    const svg = el.querySelector('svg[aria-label], svg title');
    if (svg) return (svg.getAttribute('aria-label') || svg.textContent || '').trim();
    const ti = el.getAttribute('title');
    if (ti && ti.trim()) return ti.trim();
    if (el.tagName === 'INPUT' && el.value) return el.value;
    return '';
  };
  // Un nombre sirve si trae al menos una letra, un número o un emoji (VoiceOver dice «sol», «píldora»…): «◀» o una etiqueta
  // vacía no le dicen nada a quien escucha.
  const seOye = (x) => /[\p{L}\p{N}\p{Emoji_Presentation}\uFE0F]/u.test(x || '');
  const textoEtiqueta = (l) => { if (!l) return ''; const c = l.cloneNode(true); c.querySelectorAll('input, select, textarea, option').forEach((x) => x.remove()); return c.textContent; };
  const etiquetado = (el) => seOye(el.getAttribute('aria-label')) || (!!el.getAttribute('aria-labelledby') && seOye(textoDe(el.getAttribute('aria-labelledby')))) || seOye(el.getAttribute('title')) ||
    (!!el.id && seOye(textoEtiqueta(document.querySelector(`label[for="${CSS.escape(el.id)}"]`)))) || seOye(textoEtiqueta(el.closest('label')));
  const desc = (el) => (el.id ? `#${el.id}` : `${el.tagName.toLowerCase()}${typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : ''}`);
  const controles = [...document.querySelectorAll('button, a[href], [role="button"], input[type="button"], input[type="submit"]')].filter(visible);
  const sinNombre = controles.filter((el) => !seOye(nombre(el)));
  // Fuera del lector a propósito: dentro de aria-hidden="true" y además fuera del teclado (tabindex -1) o sin verse, o un campo de
  // archivo escondido por sí mismo (se abre con su botón). Un campo visible y enfocable dentro de aria-hidden SÍ cuenta: es un error.
  const fueraDelLector = (el) => (!!el.closest('[aria-hidden="true"]') && (el.tabIndex < 0 || !visible(el))) || (el.type === 'file' && getComputedStyle(el).display === 'none');
  const todosLosCampos = [...document.querySelectorAll('input:not([type="hidden"]):not([type="button"]):not([type="submit"]):not([type="reset"]), select, textarea')].filter((el) => !fueraDelLector(el));
  const campos = todosLosCampos.filter(visible);
  const sinEtiqueta = campos.filter((el) => !etiquetado(el));
  const ocultosSinEtiqueta = todosLosCampos.filter((el) => !visible(el) && !etiquetado(el));
  const conteo = {};
  for (const el of document.querySelectorAll('[id]')) conteo[el.id] = (conteo[el.id] || 0) + 1;
  const repetidos = Object.keys(conteo).filter((k) => conteo[k] > 1);
  const vp = (document.querySelector('meta[name="viewport"]') || {}).content || '';
  const dialogos = [...document.querySelectorAll('[role="dialog"], [role="alertdialog"], dialog')];
  const dialogosSinNombre = dialogos.filter((d) => !(d.getAttribute('aria-label') || (d.getAttribute('aria-labelledby') && textoDe(d.getAttribute('aria-labelledby')))));
  return {
    sinLang: document.documentElement.getAttribute('lang') ? 0 : 1,
    zoomBloqueado: /user-scalable\s*=\s*(no|0)\b|maximum-scale\s*=\s*1(\.0+)?\b/i.test(vp) ? 1 : 0,
    controlesSinNombre: sinNombre.length,
    camposSinEtiqueta: sinEtiqueta.length,
    camposOcultosSinEtiqueta: ocultosSinEtiqueta.length,
    imagenesSinAlt: [...document.querySelectorAll('img')].filter((i) => !i.hasAttribute('alt')).length,
    idsDuplicados: repetidos.length,
    dialogosSinNombre: dialogosSinNombre.length,
    ejemplos: {
      controlesSinNombre: sinNombre.slice(0, 4).map(desc),
      camposSinEtiqueta: sinEtiqueta.slice(0, 4).map(desc),
      camposOcultosSinEtiqueta: ocultosSinEtiqueta.slice(0, 4).map(desc),
      idsDuplicados: repetidos.slice(0, 4),
      dialogosSinNombre: dialogosSinNombre.slice(0, 4).map(desc)
    }
  };
}

(async () => {
  const actualizar = process.argv.includes('--actualizar');
  const base = fs.existsSync(LINEA_BASE) ? JSON.parse(fs.readFileSync(LINEA_BASE, 'utf8')) : { paginas: {} };
  const browser = await launch();
  const actual = {};
  let peor = 0;
  for (const [id, ruta] of PAGINAS) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await ctx.newPage();
    try {
      await page.goto(BASE + ruta, { waitUntil: 'load', timeout: 60000 });
      await page.waitForTimeout(900);
      const r = await page.evaluate(auditar);
      actual[id] = Object.fromEntries(METRICAS.map((m) => [m, r[m]]));
      const antes = (base.paginas || {})[id];
      const cambios = [];
      for (const m of METRICAS) {
        if (!antes) continue;
        if (antes[m] === undefined) { cambios.push(`nueva métrica ${m}=${r[m]} (guárdala con --actualizar)`); continue; }
        if (r[m] > antes[m]) { cambios.push(`EMPEORÓ ${m} ${antes[m]}→${r[m]}`); peor++; }
        else if (r[m] < antes[m]) cambios.push(`mejoró ${m} ${antes[m]}→${r[m]}`);
      }
      const resumen = METRICAS.filter((m) => r[m]).map((m) => `${m}=${r[m]}`).join(' ') || 'sin hallazgos';
      const ej = Object.entries(r.ejemplos).filter(([, v]) => v.length).map(([k, v]) => `${k}: ${v.join(', ')}`).join(' · ');
      console.log(`${id.padEnd(12)} ${resumen}${cambios.length ? '  [' + cambios.join('; ') + ']' : ''}${ej ? '\n             ej. ' + ej : ''}`);
    } catch (e) {
      console.log(`${id.padEnd(12)} NO ABRIÓ: ${e.message.split('\n')[0]}`);
      peor++;
    }
    await ctx.close();
  }
  await browser.close();
  if (actualizar) {
    fs.writeFileSync(LINEA_BASE, JSON.stringify({ _nota: 'Línea base de pruebas/accesibilidad.cjs. Solo debe bajar: al corregir, corre con --actualizar.', motor, fecha: new Date().toISOString().slice(0, 10), paginas: actual }, null, 2) + '\n');
    console.log(`Línea base guardada en ${path.relative(process.cwd(), LINEA_BASE)}.`);
    process.exit(0);
  }
  console.log(peor ? `\n${peor} punto(s) empeoraron contra la línea base.` : '\nNada empeoró contra la línea base.');
  process.exit(peor ? 1 : 0);
})();
