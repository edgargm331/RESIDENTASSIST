// Accesibilidad de lo que aparece AL TOCAR (lote 3, 22 dic 2026): complementa a accesibilidad.cjs, que mide lo que ya está en
// la página al abrir. En el Hub, las páginas públicas y las 21 apps abre cada pestaña y toca hasta N botones por pestaña
// (escalas, calculadoras, hojas, simulacros), sin tocar nada que borre, cobre, imprima, exporte, grabe, mande algo o corra
// pruebas. Después de cada toque revisa lo que apareció (nodos nuevos) y lo que se mostró (lo que ya estaba escondido), con el
// mismo criterio que accesibilidad.cjs, y registra cada campo, botón, enlace u hoja (role="dialog") que queda sin nombre para
// lector de pantalla (VoiceOver) y cada imagen sin `alt`. Cada página corre en un contexto nuevo de Playwright (sin datos
// reales) y con la red bloqueada fuera de BASE: nada sale de la computadora. Lo registrado se guarda fuera de la página, así
// que no se pierde si un toque la cambia, la recarga o bloquea el Recetario; en ese caso vuelve y sigue con el botón
// siguiente. Si la pantalla se volvió a dibujar y el botón ya no está, reabre la pestaña y lo intenta una vez más. El
// Recetario entra con un PIN de prueba (cuenta nueva en el contexto aislado) y se revisa también lo que muestra al entrar.
// Una etiqueta vacía o un puro símbolo («◀») no cuentan como nombre. Falla si encuentra algo sin nombre fuera de CONOCIDOS, si
// una página no abre o no termina, o si el PIN no entra.
// Uso:
//   python -m http.server 8111            (en la raíz del repo)
//   node pruebas/accesibilidad_tocar.cjs                 -> todas (unos 16 min)
//   node pruebas/accesibilidad_tocar.cjs mg,psiq 40      -> solo esas (separadas por coma, sin espacios), hasta 40 toques por pestaña (por defecto 30)
//   BASE=http://localhost:8111  RA_BROWSER=webkit   (opcionales)
const { launch } = require('./_pw.cjs');
const BASE = (process.env.BASE || 'http://localhost:8111').replace(/\/$/, '');
const PUBLICAS = { hub: '/', inicio: '/inicio/', diagnostico: '/diagnostico/', acceso: '/acceso/', citas: '/citas/' };
const TODAS = ['hub', 'inicio', 'diagnostico', 'acceso', 'citas', 'mg', 'gyo', 'mi', 'pedi', 'cx', 'orl', 'oftalmo', 'radio', 'derma', 'uci', 'psiq', 'geri', 'urg', 'anest', 'tyo', 'receta', 'ritmo', 'study', 'enarm', 'usmle', 'mir'];
const filtro = (process.argv[2] || '').split(',').map((x) => x.trim()).filter(Boolean);
const desconocidas = filtro.filter((a) => !TODAS.includes(a));
if (desconocidas.length || process.argv.length > 4 || (process.argv[3] !== undefined && !(Number(process.argv[3]) > 0))) {
  console.error(`Uso: node pruebas/accesibilidad_tocar.cjs [páginas separadas por coma, sin espacios] [toques por pestaña]\n${desconocidas.length ? 'No conozco: ' + desconocidas.join(', ') + '\n' : ''}Páginas: ${TODAS.join(',')}`);
  process.exit(2);
}
const APPS = filtro.length ? TODAS.filter((a) => filtro.includes(a)) : TODAS;
const N = Number(process.argv[3]) || 30;
const PIN = '482913';
// Campos sin nombre que ya cuenta la línea base de accesibilidad.cjs: se imprimen y no hacen fallar. Se quitan de aquí en la
// versión del Recetario que les ponga nombre.
const CONOCIDOS = { receta: ['bk-pass', 'bk-pass2', 'px-search', 'rx-tpl-q', 'rx-cat-q', 'rx-cat-cap', 'hist-search', 'est-free', 'caja-nota'] };
const MAX_VUELTAS = 60; // veces que un toque puede cambiar, recargar o bloquear una página antes de darla por no terminada
const PELIGRO = 'eliminar|borrar|quitar todo|fin de guardia|purg|reinici|restablec|vaciar|cerrar sesi|cerrar el d|salir|imprimir|print|pdf|descarg|export|respald|importar|compartir|copiar|prueba|probar|autodiagn|whatsapp|enviar|mandar|llamar|grabar|dictar|micr|escucha|consent|instalar|actualizar|recargar|limpiar|bloquear|candado|\\bpin\\b|olvid|desinstal|cobr|anular|emitir|solicitar|agendar|sincroniz|iniciar sesi|crear cuenta|crear mi cuenta|face id|huella|passkey|conectar|cancelar suscr|pagar|comprar|suscrib|checkout|elegir plan|mejorar plan|cambiar plan';

// Corre dentro de cada documento (también después de un cambio de página o una recarga).
function registrar() {
  window.__raPaso = 'carga';
  window.__raDocId = Math.random().toString(36).slice(2);
  const vistos = new WeakSet();
  // Mismos selectores y criterio que accesibilidad.cjs (controles con nombre, campos con etiqueta, «fuera del lector»).
  const SEL = 'input:not([type="hidden"]):not([type="button"]):not([type="submit"]):not([type="reset"]), select, textarea';
  const SELB = 'button, a[href], [role="button"], input[type="button"], input[type="submit"]';
  const SELD = '[role="dialog"], [role="alertdialog"], dialog';
  const TIPOS = [['campo', SEL], ['boton', SELB], ['hoja', SELD], ['imagen', 'img']];
  const visible = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const textoDe = (ids) => ids.split(/\s+/).map((x) => (document.getElementById(x) || {}).textContent || '').join(' ').trim();
  const fuera = (el) => (!!el.closest('[aria-hidden="true"]') && (el.tabIndex < 0 || !visible(el))) || (el.type === 'file' && getComputedStyle(el).display === 'none');
  const seOye = (x) => /[\p{L}\p{N}\p{Emoji_Presentation}\uFE0F]/u.test(x || ''); // al menos una letra, un número o un emoji (VoiceOver dice su nombre); «◀» no
  const porAria = (el) => seOye(el.getAttribute('aria-label')) || (!!el.getAttribute('aria-labelledby') && seOye(textoDe(el.getAttribute('aria-labelledby'))));
  const textoEtiqueta = (l) => { if (!l) return ''; const c = l.cloneNode(true); c.querySelectorAll('input, select, textarea, option').forEach((x) => x.remove()); return c.textContent; };
  const campoOk = (el) => porAria(el) || seOye(el.getAttribute('title')) || (!!el.id && seOye(textoEtiqueta(document.querySelector(`label[for="${CSS.escape(el.id)}"]`)))) || seOye(textoEtiqueta(el.closest('label')));
  const botonOk = (el) => {
    if (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby')) return porAria(el);
    const t = (el.innerText || el.textContent || '').trim(); if (t) return seOye(t) || seOye(el.getAttribute('title'));
    const img = el.querySelector('img[alt]'); if (img && img.alt.trim()) return seOye(img.alt);
    const svg = el.querySelector('svg[aria-label], svg title'); if (svg && (svg.getAttribute('aria-label') || svg.textContent || '').trim()) return true;
    return seOye(el.getAttribute('title')) || (el.tagName === 'INPUT' && seOye(el.value));
  };
  const hojaOk = porAria;
  const nombreOk = { campo: campoOk, boton: botonOk, hoja: hojaOk, imagen: (el) => el.hasAttribute('alt') };
  const firma = (el) => {
    let a = el.parentElement; while (a && !a.id) a = a.parentElement;
    const datos = [...el.attributes].filter((x) => x.name.startsWith('data-')).map((x) => x.name + (x.name.length < 14 ? '=' + x.value.slice(0, 18) : '')).slice(0, 2).join(',');
    return el.tagName.toLowerCase() + (el.type && el.tagName === 'INPUT' ? '[' + el.type + ']' : '') + (el.id ? '#' + el.id : '') + (datos ? '{' + datos + '}' : '') +
      (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '') + ' en ' + (a ? '#' + a.id : '-') +
      (el.getAttribute('placeholder') ? ' ph:"' + el.getAttribute('placeholder').slice(0, 30) + '"' : '') + (el.getAttribute('href') ? ' href:"' + el.getAttribute('href').slice(0, 30) + '"' : '');
  };
  // Cada elemento se revisa una sola vez. Un botón, un enlace o una hoja que todavía no se ve se deja para cuando se muestre.
  const revisarYa = (el, tipo) => {
    if (vistos.has(el) || !el.isConnected || (tipo !== 'imagen' && fuera(el))) return;
    if ((tipo === 'boton' || tipo === 'hoja') && !visible(el)) return;
    vistos.add(el);
    const r = { tipo, ok: nombreOk[tipo](el), firma: firma(el), paso: window.__raPaso, id: el.id || '' };
    try { if (window.__raPush) window.__raPush(r); } catch (e) { /* sin enlace con Node: nada que hacer */ }
  };
  // Lo que aparece: nodos nuevos.
  const iniciar = () => new MutationObserver((muts) => {
    for (const m of muts) for (const n of m.addedNodes) {
      if (n.nodeType !== 1) continue;
      for (const [tipo, sel] of TIPOS) for (const el of [...(n.matches(sel) ? [n] : []), ...n.querySelectorAll(sel)]) setTimeout(() => revisarYa(el, tipo), 80);
    }
  }).observe(document.documentElement, { childList: true, subtree: true });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
  // Lo que se muestra: lo que ya estaba en la página y ahora se ve (clase, estilo, hidden, <details>…). Node lo pide tras cada toque.
  window.__raEscanear = () => {
    for (const [tipo, sel] of TIPOS) for (const el of document.querySelectorAll(sel)) if (!vistos.has(el) && visible(el)) revisarYa(el, tipo);
  };
  // Lo que se ve al abrir ya lo mide accesibilidad.cjs: se marca como visto sin registrarlo.
  window.__raMarcarVistos = () => { for (const [, sel] of TIPOS) for (const el of document.querySelectorAll(sel)) if (visible(el)) vistos.add(el); };
}

// Imprime lo revisado en una página y devuelve cuántos hallazgos nuevos (fuera de CONOCIDOS) tuvo.
function informe(id, registros, errs, extra) {
  const conocidos = CONOCIDOS[id] || [], sabidos = new Set(), malos = {};
  for (const r of registros) {
    if (r.ok) continue;
    if (r.tipo === 'campo' && conocidos.includes(r.id)) { sabidos.add('#' + r.id); continue; }
    (malos[r.tipo + ' ' + r.firma] = malos[r.tipo + ' ' + r.firma] || new Set()).add(r.paso);
  }
  const n = (t) => registros.filter((r) => r.tipo === t).length, nuevos = Object.keys(malos).length;
  const distintos = new Set(registros.map((r) => r.tipo + ' ' + r.firma)).size;
  const conNombre = conocidos.filter((x) => registros.some((r) => r.id === x && r.ok));
  console.log(`   revisó ${n('campo')} campos, ${n('boton')} botones o enlaces, ${n('hoja')} hojas y ${n('imagen')} imágenes que aparecieron o se mostraron (${distintos} distintos) · sin nombre: ${nuevos}${extra}`);
  for (const [k, pasos] of Object.entries(malos)) console.log(`   ✗ ${k}  ← ${[...pasos].slice(0, 2).join(' | ')}`);
  if (sabidos.size) console.log(`   ya conocidos, pendientes en su propia versión (${sabidos.size}): ${[...sabidos].join(', ')}`);
  if (conNombre.length) console.log(`   AVISO: ya tienen nombre, quítalos de CONOCIDOS: ${conNombre.map((x) => '#' + x).join(', ')}`);
  if (errs.length) console.log('   errores JS: ' + [...new Set(errs)].slice(0, 3).join(' | '));
  return nuevos;
}

(async () => {
  const b = await launch();
  const resumen = []; let fallas = 0;
  for (const id of APPS) {
    const t0 = Date.now();
    const ruta = PUBLICAS[id] ? BASE + PUBLICAS[id] : `${BASE}/apps/${id}/`;
    const camino = (u) => { try { const x = new URL(u); return x.origin + x.pathname; } catch (e) { return String(u); } };
    const registros = []; const errs = [];
    let ctx = null, toques = 0, nPest = 0, cambios = 0, recargas = 0, externas = 0, docId = null, falla = '';
    try {
      ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
      await ctx.route('**/*', (r) => { if (r.request().url().startsWith(BASE + '/')) return r.continue(); externas++; return r.abort(); });
      await ctx.exposeBinding('__raPush', (_origen, r) => { if (r && r.paso !== 'carga') registros.push(r); });
      await ctx.addInitScript(registrar);
      const p = await ctx.newPage();
      ctx.on('page', (pg) => { if (pg !== p) pg.close().catch(() => {}); });
      p.on('pageerror', (e) => errs.push(e.message.slice(0, 120)));
      p.on('dialog', (d) => d.dismiss().catch(() => {}));

      const entrarRecetario = async () => { // cuenta nueva con el PIN de prueba (o desbloqueo, si la página se recargó)
        try { await p.waitForSelector('#v-create-pin:visible, #v-unlock-pin:visible', { timeout: 20000 }); } catch (e) { throw new Error('el Recetario no mostró la pantalla del PIN'); }
        if (await p.isVisible('#v-create-pin')) {
          await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN); await p.click('#btn-vault-create');
          try { await p.waitForSelector('#modal-recovery.open', { timeout: 20000 }); } catch (e) { throw new Error('el PIN de prueba no creó la cuenta del Recetario'); }
          const codigo = (await p.textContent('#rec-code-display')) || '';
          await p.click('#btn-rec-ack');
          await p.fill('#rec-confirm-4', codigo.replace(/[^A-Z0-9]/gi, '').slice(-4)); await p.click('#btn-rec-ack');
          await p.waitForSelector('#modal-recovery.open', { state: 'hidden', timeout: 20000 });
        } else {
          await p.fill('#v-unlock-pin', PIN); await p.click('#btn-unlock-pin');
        }
        await p.waitForTimeout(1500);
        const dentro = await p.evaluate(() => {
          const ve = (x) => { const el = document.getElementById(x); if (!el) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
          return !ve('vault-create-card') && !ve('vault-unlock-card') && !document.querySelector('#modal-recovery.open');
        });
        if (!dentro) throw new Error('el PIN de prueba no abrió el Recetario');
      };
      const abrir = async () => { // carga la página (al inicio o al volver) y la deja lista para tocar
        await p.goto(ruta, { waitUntil: 'load', timeout: 60000 });
        await p.waitForTimeout(1200);
        await p.evaluate(() => window.__raMarcarVistos()); // en el Recetario, la pantalla del PIN; lo que se ve al entrar sí se revisa
        if (id === 'receta') {
          await p.evaluate(() => { window.__raPaso = 'al entrar con el PIN'; });
          await entrarRecetario();
          await escanear();
        }
        docId = await p.evaluate(() => window.__raDocId);
        nPest = await p.evaluate(() => {
          const c = [...document.querySelectorAll('[data-tab], .tab-btn, .ra-tab, .bottom-nav button, nav button, [role="tab"]')]
            .filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
          c.forEach((el, i) => { el.dataset.raPest = String(i); });
          return c.length;
        });
      };
      const seFue = async () => { // ¿el último toque cambió de página, la recargó o bloqueó el Recetario?
        try {
          if (camino(p.url()) !== camino(ruta) || (await p.evaluate(() => window.__raDocId)) !== docId) return true;
          return id === 'receta' && (await p.isVisible('#vault-unlock-card'));
        } catch (e) { return true; }
      };
      const volver = async () => {
        await p.waitForLoadState('load', { timeout: 30000 }).catch(() => {});
        if (camino(p.url()) !== camino(ruta)) cambios++; else recargas++;
        if (cambios + recargas > MAX_VUELTAS) throw new Error(`más de ${MAX_VUELTAS} cambios de página, recargas o bloqueos`);
        await abrir();
      };
      const escanear = () => p.evaluate(() => window.__raEscanear()).catch(() => {});
      const abrirPestana = async (i) => { // abre la pestaña i, revisa lo que se mostró y marca sus botones; -1 si se fue de la página
        if (i >= 0) {
          await p.evaluate((i) => { const el = document.querySelector(`[data-ra-pest="${i}"]`); if (el) { window.__raPaso = 'pestaña ' + (el.innerText || el.getAttribute('aria-label') || i).trim().slice(0, 20); el.click(); } }, i).catch(() => {});
          await p.waitForTimeout(350);
          if (await seFue()) { await volver(); return -1; }
          await escanear();
        }
        return p.evaluate(([peligro, n]) => {
          const re = new RegExp(peligro, 'i');
          const nav = '[data-tab], .tab-btn, .ra-tab, .bottom-nav, nav, header, .app-header, [role="tab"]';
          document.querySelectorAll('[data-ra-toque]').forEach((el) => el.removeAttribute('data-ra-toque'));
          const c = [...document.querySelectorAll('button, [role="button"]')].filter((el) => {
            const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
            if (!(r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none') || el.disabled) return false;
            if (el.closest(nav) || el.closest('[aria-modal="true"]')) return false;
            const txt = ((el.innerText || '') + ' ' + (el.getAttribute('aria-label') || '') + ' ' + (el.title || '')).trim();
            return !re.test(txt);
          }).slice(0, n);
          c.forEach((el, k) => { el.dataset.raToque = String(k); });
          return c.length;
        }, [PELIGRO, N]);
      };

      await abrir();
      for (let i = 0; i < Math.max(nPest, 1); i++) {
        const pest = nPest > 0 ? i : -1;
        let marcados = await abrirPestana(pest), repetido = -1;
        for (let k = 0; k < marcados; k++) {
          const tocado = await p.evaluate((k) => { const el = document.querySelector(`[data-ra-toque="${k}"]`); if (!el || !el.isConnected) return false; window.__raPaso = 'toque ' + (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 24); el.click(); return true; }, k).catch(() => false);
          if (!tocado) { // la página cambió sin avisar, o el botón ya no está porque la pantalla se volvió a dibujar
            if (await seFue()) { await volver(); marcados = await abrirPestana(pest); continue; }
            if (repetido !== k) { repetido = k; marcados = await abrirPestana(pest); k--; } // reabre la pestaña y lo intenta una vez más
            continue;
          }
          toques++;
          await p.waitForTimeout(220);
          if (!(await seFue())) {
            await escanear();
            await p.keyboard.press('Escape').catch(() => {});
            await p.evaluate((peligro) => { // cierra la hoja abierta, nunca «Cerrar sesión» ni «Cerrar el día»
              const re = new RegExp(peligro, 'i');
              const x = [...document.querySelectorAll('[aria-label^="Cerrar"], .modal-close, .sheet-close, [data-close]')].find((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && !re.test((el.innerText || '') + ' ' + (el.getAttribute('aria-label') || '')); });
              if (x) x.click();
            }, PELIGRO).catch(() => {});
            await p.waitForTimeout(120);
            if (!(await seFue())) continue;
          }
          await volver(); // lo registrado ya está a salvo en Node: vuelve a la misma pestaña y sigue con el botón siguiente
          marcados = await abrirPestana(pest);
        }
      }
      await p.waitForTimeout(300);
    } catch (e) {
      falla = String(e.message || e).split('\n')[0];
    }
    console.log(`\n== ${id}: ${falla ? 'NO TERMINÓ · ' + falla + ' · ' : ''}${toques} toques en ${nPest} pestañas · ${Math.round((Date.now() - t0) / 1000)} s`);
    const nuevos = informe(id, registros, errs, ` · ${cambios} cambios de página y ${recargas} recargas o bloqueos · ${externas} envíos fuera bloqueados`);
    resumen.push([id, falla ? 'no terminó' : nuevos]); fallas += nuevos + (falla ? 1 : 0);
    if (ctx) await ctx.close().catch(() => {});
  }
  console.log('\nRESUMEN ' + resumen.map(([a, n]) => `${a}:${n}`).join(' '));
  await b.close();
  console.log(fallas ? `\n${fallas} hallazgo(s) o página(s) sin terminar: corrígelos antes de publicar.` : `\nTodo lo que aparece al tocar tiene nombre para lector de pantalla${APPS.some((a) => CONOCIDOS[a]) ? ' (salvo los ya conocidos del Recetario)' : ''}.`);
  process.exit(fallas ? 1 : 0);
})();
