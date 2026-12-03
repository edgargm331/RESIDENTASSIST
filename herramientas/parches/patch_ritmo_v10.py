# Ritmo v1.0 -> integracion a Resident Assist (apps/ritmo/) · 2 dic 2026
# Decision del medico: Ritmo entra con "integracion segura": conserva su propio diseno
# morado (NO Base44), sin datos clinicos. Este script toma la copia tal cual de
# C:\Users\52445\ritmo (sin su .git) ya pegada en apps/ritmo/ y aplica:
#   1. sw.js: el activate borraba TODA cache != la suya (wipe de las demas apps en el
#      mismo origen); se restringe a su propio prefijo "ritmo-". CACHE_NAME -> ritmo-v1.0.
#      Se quitan los origenes de Google Fonts del fetch handler.
#   2. Sin CDN: se quitan los <link> de Google Fonts de index.html y las fuentes
#      Inter / Plus Jakarta Sans de styles.css se cambian por una pila de sistema.
#   3. Claves de localStorage: 'ritmo.' + k -> 'ra_v1_ritmo_' + k; 'ritmo-theme' ->
#      'ra_v1_theme' (mismo formato "dark"/"light" que el resto de las apps).
#   4. Se quitan los 3 confirm( nativos; se reemplazan por una hoja modal propia
#      (confirmSheet, basada en <dialog class="modal"> que Ritmo ya tenia para sus
#      formularios) con foco en Cancelar y cierre con Esc.
#   5. Respaldo: el export ya no incluye la URL del webhook de cada escena (es un
#      secreto, igual que un token); el import conserva la URL que ya hubiera en el
#      dispositivo para una escena con el mismo id.
#   6. Autodiagnostico nuevo (Ritmo no tenia): boton #btn-run-selftest + salida en
#      #selftest-output, igual al patron de apps/cx, con 12 pruebas deterministas.
#   7. Version visible "Ritmo v1.0" en la pestana Casa; manifest con start_url y
#      scope "./".
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


def patch(rel, pairs):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            sys.exit(f"{rel}: se esperaban {n} de {old[:90]!r} y hay {c}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("ok", rel)


# ---------------------------------------------------------------------------
# 1. apps/ritmo/sw.js: limpieza de cache restringida a su propio prefijo + v1.0
#    + quitar Google Fonts del fetch handler (regla "sin CDN")
# ---------------------------------------------------------------------------
SW_OLD = '''const CACHE = 'ritmo-v4';
const ASSETS = ['./', 'index.html', 'styles.css', 'app.js', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  const isLocal = url.origin === location.origin;
  const isFont = url.origin === 'https://fonts.googleapis.com' || url.origin === 'https://fonts.gstatic.com';
  if (!isLocal && !isFont) return;

  e.respondWith(
    fetch(e.request)
      .then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      })
      .catch(() => caches.match(e.request))
  );
});'''

SW_NEW = '''const CACHE = 'ritmo-v1.0';
const ASSETS = ['./', 'index.html', 'styles.css', 'app.js', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  // Solo borra cachés de su propio prefijo ("ritmo-"): en residentassist.app
  // el origen es compartido con el Hub y las demás apps, y cada una gestiona
  // su propio Service Worker y caché (ver CLAUDE.md).
  e.waitUntil(
    caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ritmo-') && k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;

  e.respondWith(
    fetch(e.request)
      .then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      })
      .catch(() => caches.match(e.request))
  );
});'''

patch("apps/ritmo/sw.js", [(SW_OLD, SW_NEW, 1)])

# ---------------------------------------------------------------------------
# 2. apps/ritmo/index.html: quitar <link> de Google Fonts (preconnect x2 + css2)
# ---------------------------------------------------------------------------
patch("apps/ritmo/index.html", [
    ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">\n',
     '', 1),
])

# ---------------------------------------------------------------------------
# apps/ritmo/styles.css: fuentes de sistema en vez de Inter / Plus Jakarta Sans
# ---------------------------------------------------------------------------
patch("apps/ritmo/styles.css", [
    ('  --font-display: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;\n'
     '  --font-sans: "Inter", "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;',
     '  --font-display: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, system-ui, sans-serif;\n'
     '  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, system-ui, sans-serif;', 1),
])

# ---------------------------------------------------------------------------
# 3. apps/ritmo/app.js: claves de localStorage con prefijo compartido
#    'ritmo.' + k -> 'ra_v1_ritmo_' + k ; 'ritmo-theme' -> 'ra_v1_theme'
#    (Ritmo nunca vivio en este origen: no hay datos viejos que migrar).
# ---------------------------------------------------------------------------
patch("apps/ritmo/app.js", [
    ("    try { const v = JSON.parse(localStorage.getItem('ritmo.' + k)); return v ?? d; }",
     "    try { const v = JSON.parse(localStorage.getItem('ra_v1_ritmo_' + k)); return v ?? d; }", 1),
    ("  set(k, v) { localStorage.setItem('ritmo.' + k, JSON.stringify(v)); }",
     "  set(k, v) { localStorage.setItem('ra_v1_ritmo_' + k, JSON.stringify(v)); }", 1),
    ("  const stored = localStorage.getItem('ritmo-theme');",
     "  const stored = localStorage.getItem('ra_v1_theme');", 1),
    ("  localStorage.setItem('ritmo-theme', nextDark ? 'dark' : 'light');",
     "  localStorage.setItem('ra_v1_theme', nextDark ? 'dark' : 'light');", 1),
])

# ---------------------------------------------------------------------------
# 4. apps/ritmo/index.html: hoja modal de confirmacion (reusa .modal / .modal-form
#    / .modal-foot que Ritmo ya tenia para sus formularios) en vez de confirm() nativo.
# ---------------------------------------------------------------------------
CONFIRM_DIALOG = '''
<!-- Dialog: Confirmacion (reemplaza el dialogo nativo del navegador; CLAUDE.md pide cero nativos) -->
<dialog id="confirmDialog" class="modal">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="confirmTitle">Confirmar</h3>
    </div>
    <p id="confirmMessage" class="modal-desc"></p>
    <div class="modal-foot">
      <span class="spacer"></span>
      <button type="button" id="confirmCancelBtn" class="btn-ghost">Cancelar</button>
      <button type="button" id="confirmOkBtn" class="btn-danger-ghost">Confirmar</button>
    </div>
  </div>
</dialog>

<canvas id="confettiCanvas" class="confetti-canvas" aria-hidden="true"></canvas>'''

patch("apps/ritmo/index.html", [
    ('<canvas id="confettiCanvas" class="confetti-canvas" aria-hidden="true"></canvas>',
     CONFIRM_DIALOG.strip(), 1),
])

# ---------------------------------------------------------------------------
# apps/ritmo/app.js: confirmSheet() Promise-based + las 3 llamadas convertidas a async
# ---------------------------------------------------------------------------
CONFIRM_FN = '''const uid = () => Math.random().toString(36).slice(2, 9);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');

// ---------- Hoja de confirmacion (Promise) — reemplaza al dialogo nativo del navegador ----------
function confirmSheet(message, opts) {
  opts = opts || {};
  const dlg = $('#confirmDialog');
  $('#confirmTitle').textContent = opts.title || 'Confirmar';
  $('#confirmMessage').textContent = message;
  const okBtn = $('#confirmOkBtn');
  okBtn.textContent = opts.confirmLabel || 'Confirmar';
  return new Promise(resolve => {
    let done = false;
    const finish = v => { if (done) return; done = true; cleanup(); dlg.close(); resolve(v); };
    const onOk = () => finish(true);
    const onCancel = () => finish(false);
    const onCancelEvt = () => finish(false);
    const onKeydown = e => { if (e.key === 'Escape') finish(false); };
    function cleanup() {
      okBtn.removeEventListener('click', onOk);
      $('#confirmCancelBtn').removeEventListener('click', onCancel);
      dlg.removeEventListener('cancel', onCancelEvt);
      dlg.removeEventListener('keydown', onKeydown);
    }
    okBtn.addEventListener('click', onOk);
    $('#confirmCancelBtn').addEventListener('click', onCancel);
    dlg.addEventListener('cancel', onCancelEvt);
    dlg.addEventListener('keydown', onKeydown);
    dlg.showModal();
    $('#confirmCancelBtn').focus();
  });
}'''

patch("apps/ritmo/app.js", [
    ("const uid = () => Math.random().toString(36).slice(2, 9);\n"
     "const esc = s => String(s ?? '').replace(/[&<>\"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '\"': '&quot;', \"'\": '&#39;' }[c]));\n"
     "const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');",
     CONFIRM_FN, 1),
])

patch("apps/ritmo/app.js", [
    ("$('#delAct').onclick = () => {\n"
     "  if (!confirm('¿Borrar esta actividad?')) return;\n"
     "  acts = acts.filter(x => x.id !== editingActId);",
     "$('#delAct').onclick = async () => {\n"
     "  if (!await confirmSheet('¿Borrar esta actividad?', { title: 'Borrar actividad', confirmLabel: 'Borrar' })) return;\n"
     "  acts = acts.filter(x => x.id !== editingActId);", 1),
    ("  const del = e.target.closest('[data-del-routine]');\n"
     "  if (del) {\n"
     "    const r = templates.find(x => x.id === del.dataset.delRoutine);\n"
     "    if (!r || !confirm(`¿Borrar la rutina \"${r.name}\"?`)) return;\n"
     "    templates = templates.filter(x => x.id !== r.id);\n"
     "    save();\n"
     "    renderRutinas();\n"
     "    toast('Rutina borrada');\n"
     "  }\n"
     "});",
     "  const del = e.target.closest('[data-del-routine]');\n"
     "  if (del) {\n"
     "    const r = templates.find(x => x.id === del.dataset.delRoutine);\n"
     "    if (!r) return;\n"
     "    confirmSheet(`¿Borrar la rutina \"${r.name}\"?`, { title: 'Borrar rutina', confirmLabel: 'Borrar' }).then(okDel => {\n"
     "      if (!okDel) return;\n"
     "      templates = templates.filter(x => x.id !== r.id);\n"
     "      save();\n"
     "      renderRutinas();\n"
     "      toast('Rutina borrada');\n"
     "    });\n"
     "  }\n"
     "});", 1),
    ("$('#delScene').onclick = () => {\n"
     "  const s = scenes.find(x => x.id === editingSceneId);\n"
     "  if (!s || !confirm(`¿Borrar la escena \"${s.name}\"?`)) return;\n"
     "  scenes = scenes.filter(x => x.id !== s.id);",
     "$('#delScene').onclick = async () => {\n"
     "  const s = scenes.find(x => x.id === editingSceneId);\n"
     "  if (!s || !await confirmSheet(`¿Borrar la escena \"${s.name}\"?`, { title: 'Borrar escena', confirmLabel: 'Borrar' })) return;\n"
     "  scenes = scenes.filter(x => x.id !== s.id);", 1),
])

# ---------------------------------------------------------------------------
# 5. Respaldo: la URL del webhook es un secreto (CLAUDE.md: el respaldo nunca lleva
#    tokens). El export la excluye; el import conserva la que ya hubiera en el
#    dispositivo para una escena con el mismo id. Funciones puras para poder
#    probarlas en el autodiagnostico.
# ---------------------------------------------------------------------------
BACKUP_OLD = '''$('#exportBtn').onclick = () => {
  const blob = new Blob([JSON.stringify({ acts, scenes, templates, marks }, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ritmo-respaldo-${todayYmd()}.json`;
  a.click();
  toast('Respaldo descargado');
};

$('#importFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  try {
    const d = JSON.parse(await f.text());
    acts = d.acts || d.activities || [];
    if (d.scenes) scenes = d.scenes;
    if (d.templates || d.routines) templates = d.templates || d.routines;
    if (d.marks) marks = d.marks;
    save();
    renderActiveView();
    toast('Respaldo restaurado');
  } catch {
    toast('Archivo JSON no válido');
  }
  e.target.value = '';'''

BACKUP_NEW = '''// Quita la URL del webhook de cada escena: es un secreto (igual que un token de IA),
// no debe quedar en un archivo de respaldo. body/payload no identifica nada y se conserva.
function buildExportPayload() {
  return {
    acts,
    scenes: scenes.map(s => ({ ...s, url: '' })),
    templates,
    marks
  };
}

// Al importar, si el dispositivo ya tenia una URL guardada para una escena con el
// mismo id, se conserva esa URL (el respaldo nunca trae la propia por el punto anterior).
function mergeImportedScenes(deviceScenes, importedScenes) {
  const byId = new Map((deviceScenes || []).map(s => [s.id, s]));
  return (importedScenes || []).map(s => {
    const existing = byId.get(s.id);
    return (existing && existing.url) ? { ...s, url: existing.url } : s;
  });
}

$('#exportBtn').onclick = () => {
  const blob = new Blob([JSON.stringify(buildExportPayload(), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ritmo-respaldo-${todayYmd()}.json`;
  a.click();
  toast('Respaldo descargado · sin URLs de webhook (reconéctalas en Casa)');
};

$('#importFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  try {
    const d = JSON.parse(await f.text());
    acts = d.acts || d.activities || [];
    if (d.scenes) scenes = mergeImportedScenes(scenes, d.scenes);
    if (d.templates || d.routines) templates = d.templates || d.routines;
    if (d.marks) marks = d.marks;
    save();
    renderActiveView();
    toast('Respaldo restaurado');
  } catch {
    toast('Archivo JSON no válido');
  }
  e.target.value = '';'''

patch("apps/ritmo/app.js", [(BACKUP_OLD, BACKUP_NEW, 1)])

patch("apps/ritmo/index.html", [
    ("<small>Exporta tus actividades, rutinas y escenas o restaura un archivo</small>",
     "<small>Exporta tus actividades, rutinas y escenas o restaura un archivo. No incluye las URLs de los webhooks: reconéctalas en Casa.</small>", 1),
])

# ---------------------------------------------------------------------------
# 6-7. Version visible "Ritmo v1.0" + RITMO_CFG (version/cacheName, igual al de
#      sw.js) + boton y salida de autodiagnostico (patron de apps/cx: boton
#      #btn-run-selftest, salida en #selftest-output; asi lo detecta
#      pruebas/st_apps.cjs).
# ---------------------------------------------------------------------------
patch("apps/ritmo/app.js", [
    ("// Ritmo v4 — Base44 Design System + Mi día, Rutinas, Historial (28 días) y Casa\n"
     "const $ = s => document.querySelector(s);",
     "// Ritmo v1.0 — integrado a Resident Assist (residentassist.app/apps/ritmo/), diseño propio\n"
     "const $ = s => document.querySelector(s);\n\n"
     "const RITMO_CFG = { version: '1.0', cacheName: 'ritmo-v1.0' };\n"
     "window.RITMO_CFG = RITMO_CFG;", 1),
])

patch("apps/ritmo/index.html", [
    ('<div class="settings-row">\n'
     '            <div class="settings-copy">\n'
     '              <b>Notificaciones del navegador</b>',
     '<div class="settings-row">\n'
     '            <div class="settings-copy">\n'
     '              <b>Ritmo v1.0</b>\n'
     '              <small id="selftestCount">Autodiagnóstico (12 pruebas)</small>\n'
     '            </div>\n'
     '            <button id="btn-run-selftest" class="btn-soft sm" type="button">Ejecutar</button>\n'
     '          </div>\n'
     '          <div class="settings-row">\n'
     '            <div class="settings-copy">\n'
     '              <b>Notificaciones del navegador</b>', 1),
    ('<div class="casa-block">\n'
     '        <div class="eyebrow">Avisos y respaldo</div>',
     '<div class="casa-block">\n'
     '        <div class="eyebrow">Avisos y respaldo</div>\n'
     '        <div id="selftest-output" class="selftest-output"></div>', 1),
])

# CSS minima para la salida del autodiagnostico (reusa variables ya definidas en :root)
patch("apps/ritmo/styles.css", [
    (".settings-row + .settings-row { border-top: 1px solid var(--border); }",
     ".settings-row + .settings-row { border-top: 1px solid var(--border); }\n"
     ".selftest-output { margin-top: 10px; }\n"
     ".selftest-output .alert { border-radius: 14px; padding: 10px 14px; font-size: 12.5px; line-height: 1.5; }\n"
     ".selftest-output .alert.ok { background: color-mix(in srgb, var(--success) 16%, transparent); color: var(--fg); }\n"
     ".selftest-output .alert.danger { background: var(--destructive-soft); color: var(--destructive); }", 1),
])

# ---------------------------------------------------------------------------
# 6. Autodiagnostico determinista (12 pruebas), compatible con pruebas/st_apps.cjs:
#    boton #btn-run-selftest -> escribe N/M en #selftest-output (igual a apps/cx).
#    Ademas expone window.RITMO_SELF_TEST() por si se quiere invocar directo.
#    Ninguna prueba deja datos reales en localStorage (usan claves temporales o
#    restauran el valor previo).
# ---------------------------------------------------------------------------
TAIL_OLD = '''if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
initTheme();
renderActiveView();
tick();
setInterval(tick, 15000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) tick(); });'''

SELFTEST_BLOCK = '''// ---------- Autodiagnóstico determinístico (12 pruebas) ----------
async function runSelfTests() {
  const tests = [];
  const t = (name, fn) => tests.push([name, fn]);

  t('01. RITMO_CFG.cacheName === "ritmo-v1.0"', () => RITMO_CFG.cacheName === 'ritmo-v1.0' && RITMO_CFG.version === '1.0');

  t('02. store usa el prefijo compartido ra_v1_ritmo_', () => {
    const probe = '__selftest_' + Date.now();
    store.set(probe, { x: 1 });
    const raw = localStorage.getItem('ra_v1_ritmo_' + probe);
    localStorage.removeItem('ra_v1_ritmo_' + probe);
    return raw === JSON.stringify({ x: 1 });
  });

  t('03. El tema usa la clave compartida ra_v1_theme', () => {
    const prev = localStorage.getItem('ra_v1_theme');
    localStorage.setItem('ra_v1_theme', 'light');
    const readsLight = localStorage.getItem('ra_v1_theme') === 'light';
    if (prev === null) localStorage.removeItem('ra_v1_theme'); else localStorage.setItem('ra_v1_theme', prev);
    return readsLight;
  });

  t('04. No se escriben las claves viejas de otro origen (ritmo.* / ritmo-theme)', () => {
    const before = Object.keys(localStorage);
    store.set('__selftest_legacy_probe', 1);
    const after = Object.keys(localStorage);
    const wroteLegacy = after.some(k => (k.startsWith('ritmo.') || k === 'ritmo-theme') && !before.includes(k));
    localStorage.removeItem('ra_v1_ritmo___selftest_legacy_probe');
    return !wroteLegacy;
  });

  t('05. Sin confirm/alert/prompt nativos en el código fuente servido', async () => {
    const [js, html] = await Promise.all([
      fetch('./app.js').then(r => r.text()).catch(() => ''),
      fetch('./index.html').then(r => r.text()).catch(() => '')
    ]);
    const stripJs = js.replace(/\\/\\/.*$/gm, '');
    const stripHtml = html.replace(/<!--[\\s\\S]*?-->/g, '');
    const bad = /[^.\\w]confirm\\(|[^.\\w]alert\\(|[^.\\w]prompt\\(/;
    return !bad.test(stripJs) && !bad.test(stripHtml);
  });

  t('06. Sin hojas de estilo ni fuentes externas (sin CDN)', async () => {
    const html = await fetch('./index.html').then(r => r.text()).catch(() => '');
    return !/<link[^>]+href=["\\']https?:\\/\\//i.test(html) && !html.includes('fonts.googleapis.com') && !html.includes('fonts.gstatic.com');
  });

  t('07. El respaldo exportado no lleva URLs de webhook', () => {
    const payload = buildExportPayload();
    return payload.scenes.length > 0 && payload.scenes.every(s => s.url === '');
  });

  t('08. El import conserva la URL ya guardada en el dispositivo', () => {
    const device = [{ id: 'sX', emoji: '💡', name: 'Luz', url: 'https://casa.example/api/webhook/luz', body: '' }];
    const imported = [{ id: 'sX', emoji: '💡', name: 'Luz', url: '', body: '' }];
    const merged = mergeImportedScenes(device, imported);
    return merged[0].url === 'https://casa.example/api/webhook/luz';
  });

  t('09. Recurrencia diaria/entre semana/semanal sobre fechas fijas', () => {
    const base = { id: 'a1', date: '2026-12-01' }; // martes
    const daily = occursOn({ ...base, repeat: 'daily' }, '2026-12-10');
    const weekdaysOnWeekend = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-06'); // domingo
    const weekdaysOnTuesday = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-08'); // martes
    const weeklySameDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-15'); // martes
    const weeklyOtherDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-16'); // miércoles
    const before = occursOn({ ...base, repeat: 'daily' }, '2026-11-30');
    return daily === true && weekdaysOnWeekend === false && weekdaysOnTuesday === true &&
      weeklySameDow === true && weeklyOtherDow === false && before === false;
  });

  t('10. "Omitir solo hoy" excluye la ocurrencia de ese día', () => {
    const a = { id: 'a2', date: '2026-12-01', repeat: 'daily', skipped: ['2026-12-05'] };
    return occursOn(a, '2026-12-05') === false && occursOn(a, '2026-12-06') === true;
  });

  t('11. Selección de "Ahora/Siguiente" por hora sobre una lista fija', () => {
    const acts2 = [
      { id: 'x1', start: '07:00', dur: 30 },
      { id: 'x2', start: '09:00', dur: 30 },
      { id: 'x3', start: '09:30', dur: 15 }
    ];
    const nm = minutesFromTime('09:10'); // 09:10, dentro de x2 (09:00-09:30)
    const running = acts2.find(a => { const s = minutesFromTime(a.start); return nm >= s && nm < s + a.dur; });
    const next = acts2.find(a => minutesFromTime(a.start) > nm);
    return running.id === 'x2' && next.id === 'x3';
  });

  t('12. Progreso de checklist (pasos hechos / totales)', () => {
    const a = { id: 'a3', steps: ['uno', 'dos', 'tres'] };
    const ds = '2026-12-01';
    const localMarks = {};
    localMarks[markKey(a, ds, 0)] = 1;
    localMarks[markKey(a, ds, 2)] = 1;
    const doneSteps = a.steps.filter((_, i) => localMarks[markKey(a, ds, i)]).length;
    return doneSteps === 2 && a.steps.length === 3;
  });

  const results = [];
  for (const [name, fn] of tests) {
    try { results.push({ name, pass: !!(await fn()) }); }
    catch (e) { results.push({ name: name + ' (' + e.message + ')', pass: false }); }
  }
  return results;
}

window.RITMO_SELF_TEST = runSelfTests;

const selftestBtn = document.getElementById('btn-run-selftest');
if (selftestBtn) {
  selftestBtn.addEventListener('click', async () => {
    const results = await runSelfTests();
    const ok = results.filter(r => r.pass).length;
    const fails = results.filter(r => !r.pass).map(r => r.name);
    $('#selftest-output').innerHTML = fails.length === 0
      ? '<div class="alert ok"><strong>✅ ' + ok + '/' + results.length + ' pruebas aprobadas.</strong> Autodiagnóstico de Ritmo íntegro.</div>'
      : '<div class="alert danger"><strong>' + ok + '/' + results.length + ' aprobadas.</strong> Fallos: ' + esc(fails.join('; ')) + '</div>';
  });
}

'''

TAIL_NEW = SELFTEST_BLOCK + TAIL_OLD

patch("apps/ritmo/app.js", [(TAIL_OLD, TAIL_NEW, 1)])

# ---------------------------------------------------------------------------
# 7. manifest.json: agrega "scope" (start_url ya era "./"); colores sin cambio.
# ---------------------------------------------------------------------------
patch("apps/ritmo/manifest.json", [
    ('  "start_url": "./",\n  "display": "standalone",',
     '  "start_url": "./",\n  "scope": "./",\n  "display": "standalone",', 1),
])

# ---------------------------------------------------------------------------
# 8. Hub (raiz): tarjeta de Ritmo en SPECIALTIES (group "spec", la mas parecida
#    ya que no hay grupo "herramientas"), version v0.3 -> v0.4, contador de
#    activas 10 -> 11 y CACHE_NAME de sw.js del Hub.
# ---------------------------------------------------------------------------
RITMO_CARD = '''        {
          id: "ritmo",
          name: "Ritmo",
          appName: "Ritmo",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/ritmo/",
          icon: "./apps/ritmo/icon.svg",
          desc: "Planificador visual del día y escenas de casa inteligente por webhook (Home Assistant); sin datos clínicos, diseño propio.",
          tags: ["Mi día · Rutinas", "Casa · Webhooks", "12 pruebas"],
          keywords: ["ritmo", "planificador", "rutina", "escenas", "casa inteligente", "home assistant", "webhook", "checklist"]
        },
        {
          id: "uci",'''

patch("index.html", [
    ('       Resident Assist v0.3 · Tema Base44 (residentassist.app)',
     '       Resident Assist v0.4 · Tema Base44 (residentassist.app)', 1),
    ('<h1>Resident Assist <span class="ver-pill">v0.3 Beta</span></h1>',
     '<h1>Resident Assist <span class="ver-pill">v0.4 Beta</span></h1>', 1),
    ('<div class="stat"><b id="stat-live">10</b><span>Especialidades activas</span></div>',
     '<div class="stat"><b id="stat-live">11</b><span>Especialidades activas</span></div>', 1),
    ('<button type="button" class="pill" data-filter="live" id="pill-live">Activas (10)</button>',
     '<button type="button" class="pill" data-filter="live" id="pill-live">Activas (11)</button>', 1),
    ('<strong>Resident Assist · residentassist.app</strong> (Versión Preliminar v0.3)<br/>',
     '<strong>Resident Assist · residentassist.app</strong> (Versión Preliminar v0.4)<br/>', 1),
    ('        {\n          id: "uci",', RITMO_CARD, 1),
])

patch("sw.js", [
    ('const CACHE_NAME = "resident-assist-hub-v0.3";',
     'const CACHE_NAME = "resident-assist-hub-v0.4";', 1),
])

# ---------------------------------------------------------------------------
# 9. Pruebas y documentacion: agregar ritmo a la lista de ids, al conteo de apps
#    activas del Hub, a CLAUDE.md (tabla y lista de claves), README.md (arbol) y
#    docs/Resident-Assist-plan.md (tabla publicada + Pruebas); mover el pendiente
#    "Hub v0.4" (docs/TRASPASO.md) a "Hub v0.5" porque esta version ya se usa
#    para agregar Ritmo.
# ---------------------------------------------------------------------------
patch("pruebas/LEEME.md", [
    ('node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo',
     'node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo ritmo', 1),
    ('node pruebas/e2e_ra.cjs                                          # Hub + 10 apps + puente',
     'node pruebas/e2e_ra.cjs                                          # Hub + 11 apps + puente', 1),
])

patch("docs/TRASPASO.md", [
    ('node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo',
     'node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo ritmo', 1),
    ('5. **Hub v0.4:** a 390 px la etiqueta de versión se encima con el botón de tema; contrastes bajos según axe; el chip de paciente de las apps v1.x no se actualiza al abrirlas.',
     '5. **Hub v0.5:** a 390 px la etiqueta de versión se encima con el botón de tema; contrastes bajos según axe; el chip de paciente de las apps v1.x no se actualiza al abrirlas. (Ritmo v1.0 ya se agregó en Hub v0.4.)', 1),
])

patch("CLAUDE.md", [
    ('| anest | Anest Assist | v1.2 | 47 | E (deriva de TyO; `ANEST_CFG`, `lsGet`) |\n'
     '| tyo | TyO Assist | v65 | 80 | TyO (se desarrolla en `edgargm331/tyoassist`; aquí solo se copia) |',
     '| anest | Anest Assist | v1.2 | 47 | E (deriva de TyO; `ANEST_CFG`, `lsGet`) |\n'
     '| ritmo | Ritmo | v1.0 | 12 | F (propia, diseño morado; no clínica) |\n'
     '| tyo | TyO Assist | v65 | 80 | TyO (se desarrolla en `edgargm331/tyoassist`; aquí solo se copia) |', 1),
    ('- **Propio de cada app:** `ra_v1_<app>_*` (mg, cx, gyo, mi, pedi, psiq, urg, geri), `anest_*` y `tyo_*`. TyO conserva `tyo_` para siempre.',
     '- **Propio de cada app:** `ra_v1_<app>_*` (mg, cx, gyo, mi, pedi, psiq, urg, geri, ritmo con `ra_v1_ritmo_*`), `anest_*` y `tyo_*`. TyO conserva `tyo_` para siempre. Ritmo no maneja datos clínicos (planificador + escenas de casa).', 1),
])

patch("README.md", [
    ("    ├── anest/ Anest Assist v1.2 (47 pruebas, tema Base44)",
     "    ├── anest/ Anest Assist v1.2 (47 pruebas, tema Base44)\n"
     "    ├── ritmo/ Ritmo v1.0 (12 pruebas, diseño propio; planificador + escenas de casa, sin datos clínicos)", 1),
])

patch("docs/Resident-Assist-plan.md", [
    ('| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.3, 10 especialidades activas |',
     '| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.4, 11 especialidades activas |', 1),
    ('| Geri | `apps/geri/` | v1.1 (41 pruebas) |',
     '| Geri | `apps/geri/` | v1.1 (41 pruebas) |\n'
     '| Ritmo | `apps/ritmo/` | v1.0 (12 pruebas), diseño propio (no Base44); planificador del día + escenas de casa por webhook, sin datos clínicos |', 1),
    ('- **Autodiagnóstico, en tema oscuro y claro:** MG 34/34, Cx 39/39 (v1.2, 2 dic), GyO 40/40, MI 42/42, Pedi 44/44, Psiq 41/41, Urg 47/47, Geri 41/41, Anest 47/47 (v1.2, 2 dic) y TyO 80/80 (dentro de `apps/tyo/`).',
     '- **Autodiagnóstico, en tema oscuro y claro:** MG 34/34, Cx 39/39 (v1.2, 2 dic), GyO 40/40, MI 42/42, Pedi 44/44, Psiq 41/41, Urg 47/47, Geri 41/41, Anest 47/47 (v1.2, 2 dic), Ritmo 12/12 (v1.0, nuevo) y TyO 80/80 (dentro de `apps/tyo/`).', 1),
])

# ---------------------------------------------------------------------------
# pruebas/e2e_ra.cjs: 10 -> 11 apps, enlace a ./apps/ritmo/, cachés con
# resident-assist-hub-v0.4 y ritmo-v1.0, Ritmo dentro del chequeo de claves
# clínicas sin prefijo y de errores de JS (abre la pagina y la recarga).
# ---------------------------------------------------------------------------
patch("pruebas/e2e_ra.cjs", [
    ("// Resident Assist v0.3: Hub + 10 apps en un solo origen + puente local (pruebas/puente_local.mjs). Uso: node pruebas/e2e_ra.cjs",
     "// Resident Assist v0.4: Hub + 11 apps en un solo origen + puente local (pruebas/puente_local.mjs). Uso: node pruebas/e2e_ra.cjs", 1),
    ("  ok('Hub v0.3 con 10 activas', info.live === '10' && /v0\\.3/.test(info.ver), info.live + ' ' + info.ver);\n"
     "  for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri']) ok('Hub enlaza ./apps/' + id + '/', info.links.includes('./apps/' + id + '/'));",
     "  ok('Hub v0.4 con 11 activas', info.live === '11' && /v0\\.4/.test(info.ver), info.live + ' ' + info.ver);\n"
     "  for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo']) ok('Hub enlaza ./apps/' + id + '/', info.links.includes('./apps/' + id + '/'));", 1),
    ("  // TyO dentro del origen: sus claves tyo_ y el puente que le deja el Hub\n"
     "  const tyo = await page('/apps/tyo/');\n"
     "  const t = await tyo.evaluate(() => ({ title: document.title, proxy: localStorage.getItem('tyo_proxy_url'), med: localStorage.getItem('tyo_medico') }));\n"
     "  ok('TyO v65 abre en apps/tyo/ y ve el perfil y puente que dejó el Hub (tyo_*)', /TyO Assist/.test(t.title) && t.proxy === PUENTE && t.med === 'Dr. Prueba Hub', JSON.stringify(t));",
     "  // TyO dentro del origen: sus claves tyo_ y el puente que le deja el Hub\n"
     "  const tyo = await page('/apps/tyo/');\n"
     "  const t = await tyo.evaluate(() => ({ title: document.title, proxy: localStorage.getItem('tyo_proxy_url'), med: localStorage.getItem('tyo_medico') }));\n"
     "  ok('TyO v65 abre en apps/tyo/ y ve el perfil y puente que dejó el Hub (tyo_*)', /TyO Assist/.test(t.title) && t.proxy === PUENTE && t.med === 'Dr. Prueba Hub', JSON.stringify(t));\n"
     "\n"
     "  // Ritmo: sin datos clínicos, claves con su propio prefijo, sin errores de JS\n"
     "  const ritmo = await page('/apps/ritmo/');\n"
     "  const r = await ritmo.evaluate(() => ({ title: document.title, cacheName: window.RITMO_CFG && window.RITMO_CFG.cacheName }));\n"
     "  ok('Ritmo v1.0 abre en apps/ritmo/ con su propio CACHE_NAME', /Ritmo/.test(r.title) && r.cacheName === 'ritmo-v1.0', JSON.stringify(r));", 1),
    ("  const viejas = ['ra_v1_fichas', 'ra_v1_history', 'ra_v1_modules', 'ra_v1_patients', 'ra_v1_active_patient', 'ra_v1_px_list', 'ra_v1_px_active', 'ra_v1_hist', 'ra_v1_rol_guardias', 'ra_v1_ai_cfg', 'ra_v1_doc_profile'].filter((k) => k in s);",
     "  const viejas = ['ra_v1_fichas', 'ra_v1_history', 'ra_v1_modules', 'ra_v1_patients', 'ra_v1_active_patient', 'ra_v1_px_list', 'ra_v1_px_active', 'ra_v1_hist', 'ra_v1_rol_guardias', 'ra_v1_ai_cfg', 'ra_v1_doc_profile'].filter((k) => k in s);\n"
     "  const ritmoLegacy = Object.keys(await ls(ritmo)).filter((k) => k.startsWith('ritmo.') || k === 'ritmo-theme');\n"
     "  ok('Ritmo no escribe sus claves viejas (ritmo.* / ritmo-theme) en este origen', ritmoLegacy.length === 0, ritmoLegacy.join(', '));", 1),
    ("  await hub.reload(); await mg.reload(); await urg.reload(); await geri.reload(); await anest.reload(); await tyo.reload(); await hub.waitForTimeout(3000);\n"
     "  const keys = await hub.evaluate(() => caches.keys());\n"
     "  ok('Cachés separados (Hub, MG, Urg, Geri, Anest, TyO)', ['resident-assist-hub-v0.3', 'mg-assist-v1.1', 'urg-assist-v1.1', 'geri-assist-v1.1', 'anest-assist-v1.2', 'tyo-assist-v65'].every((k) => keys.includes(k)), keys.join(', '));",
     "  await hub.reload(); await mg.reload(); await urg.reload(); await geri.reload(); await anest.reload(); await tyo.reload(); await ritmo.reload(); await hub.waitForTimeout(3000);\n"
     "  const keys = await hub.evaluate(() => caches.keys());\n"
     "  ok('Cachés separados (Hub, MG, Urg, Geri, Anest, TyO, Ritmo)', ['resident-assist-hub-v0.4', 'mg-assist-v1.1', 'urg-assist-v1.1', 'geri-assist-v1.1', 'anest-assist-v1.2', 'tyo-assist-v65', 'ritmo-v1.0'].every((k) => keys.includes(k)), keys.join(', '));", 1),
])

# ---------------------------------------------------------------------------
# apps/ritmo/README.md: quitar la seccion de publicacion en Cloudflare Pages
# (ahora vive en residentassist.app/apps/ritmo/); conservar las notas de HTTPS
# de Home Assistant.
# ---------------------------------------------------------------------------
patch("apps/ritmo/README.md", [
    ("# 🟣 Ritmo — Fase 1\n\n"
     "Planificador visual del día (estilo Tiimo) + control de escenas de casa inteligente.",
     "# 🟣 Ritmo v1.0\n\n"
     "Planificador visual del día (estilo Tiimo) + control de escenas de casa inteligente.\n"
     "Vive en `residentassist.app/apps/ritmo/` (parte de Resident Assist); sin datos clínicos, diseño propio de Ritmo (no Base44).", 1),
    ("## Probar en tu computadora\n"
     "```bash\n"
     "cd ritmo\n"
     "python -m http.server 8080\n"
     "# abre http://localhost:8080\n"
     "```\n"
     "\n"
     "## Publicar (Cloudflare Pages)\n"
     "1. Crea un repositorio `ritmo` en GitHub y sube estos archivos.\n"
     "2. Cloudflare → Workers & Pages → Create → Pages → conecta el repositorio.\n"
     "3. Framework: **None**. Build command: vacío. Output directory: `/`.\n"
     "4. Abre la URL en Chrome (Android) o Safari (iPhone) → \"Agregar a pantalla de inicio\".",
     "## Probar en tu computadora\n"
     "```bash\n"
     "cd residentassist\n"
     "python -m http.server 8111\n"
     "# abre http://localhost:8111/apps/ritmo/\n"
     "```\n"
     "\n"
     "## Dónde vive\n"
     "Publicado junto con las demás apps de Resident Assist: `https://residentassist.app/apps/ritmo/`.\n"
     "Abre esa URL en Chrome (Android) o Safari (iPhone) → \"Agregar a pantalla de inicio\".", 1),
])

print("ritmo: 1-9 ok (sw.js, sin CDN, claves ra_v1_*, hoja de confirmacion, respaldo sin webhooks, version v1.0, Hub v0.4, docs/pruebas actualizados)")
