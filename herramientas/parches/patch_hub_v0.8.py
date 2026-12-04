# Hub v0.8: restaurar un respaldo ya no sobrescribe sin preguntar (hoja de revisión + deshacer en memoria).
import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
files = {}
crlf = {}
CRLF, LF = chr(13) + chr(10), chr(10)
def load(p):
    if p not in files:
        with io.open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f: raw = f.read()
        crlf[p] = CRLF in raw
        files[p] = raw.replace(CRLF, LF)
    return files[p]
def rep(p, viejo, nuevo, veces=1):
    t = load(p); n = t.count(viejo)
    assert n == veces, "%s: se esperaban %d y hay %d de: %r" % (p, veces, n, viejo[:70])
    files[p] = t.replace(viejo, nuevo)

H = "index.html"
rep(H, "Resident Assist v0.7 · Tema Base44", "Resident Assist v0.8 · Tema Base44")
rep(H, '<span class="ver-pill">v0.7 Beta</span>', '<span class="ver-pill">v0.8 Beta</span>')
rep(H, "(Versión Preliminar v0.7)", "(Versión Preliminar v0.8)")

# CSS
rep(H, "    .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }\n",
"""    .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
    .toast.act { pointer-events: auto; display: flex; align-items: center; gap: 12px; }
    .toast-act { background: transparent; border: 1px solid currentColor; color: inherit; border-radius: 10px; padding: 5px 11px; font: inherit; font-weight: 750; cursor: pointer; white-space: nowrap; }
    .rv-group { border: 1px solid var(--line); background: var(--tint-1); border-radius: 14px; padding: 10px 12px; margin-top: 8px; }
    .rv-group strong { font-size: 14px; }
    .rv-badges { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
    .rv-badge { font-size: 12px; font-weight: 700; padding: 3px 9px; border-radius: 999px; border: 1px solid var(--line-2); color: var(--text-2); }
    .rv-badge.rep { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .rv-badge.add { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
    .rv-keys { font-size: 11.5px; color: var(--muted); line-height: 1.4; margin-top: 6px; word-break: break-word; }
""")

# HTML: botón deshacer y hoja de revisión
rep(H, """<input type="file" id="bk-file" accept=".json" style="display:none" /></label>
        </div>""",
"""<input type="file" id="bk-file" accept=".json" style="display:none" /></label>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-bk-undo" style="display:none">Deshacer última restauración</button>
        </div>""")
rep(H, '  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n',
"""  <div class="modal-backdrop" id="modal-restore">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="rv-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="rv-title">Revisar antes de restaurar</h3></div>
      <p class="cfg-help" id="rv-meta"></p>
      <div id="rv-warn"></div>
      <div id="rv-groups"></div>
      <p class="cfg-help">No se muestran valores ni datos de pacientes. Nunca se restauran tokens ni API keys. Podrás deshacer mientras esta página siga abierta.</p>
      <div class="btn-row">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-rv-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary btn-sm" id="btn-rv-go">Restaurar</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
""")

# Toast: se limpia el modo con acción
rep(H, """        el.textContent = msg;
        el.classList.add("show");
        clearTimeout(showToast._t);
        showToast._t = setTimeout(() => el.classList.remove("show"), 2600);
      }""",
"""        el.textContent = msg;
        el.classList.remove("act");
        el.classList.add("show");
        clearTimeout(showToast._t);
        showToast._t = setTimeout(() => el.classList.remove("show"), 2600);
      }
      // Toast con un botón de acción (p. ej. «Deshacer»); dura más para dar tiempo de pulsarlo.
      function showActionToast(msg, label, fn) {
        const el = $("toast");
        el.textContent = "";
        const sp = document.createElement("span"); sp.textContent = msg;
        const b = document.createElement("button"); b.type = "button"; b.className = "toast-act"; b.textContent = label;
        b.addEventListener("click", () => { el.classList.remove("show", "act"); fn(); });
        el.appendChild(sp); el.appendChild(b);
        el.classList.add("show", "act");
        clearTimeout(showToast._t);
        showToast._t = setTimeout(() => el.classList.remove("show", "act"), 10000);
      }""")

# Núcleo puro + hoja
rep(H, "      async function deriveKey(pass, salt, iter) {",
"""      const BK_APP_IDS = ["mg", "cx", "gyo", "mi", "pedi", "psiq", "urg", "geri", "orl", "oftalmo", "radio", "receta", "ritmo"];
      const BK_LABELS = { mg: "MG Assist", cx: "Cx Assist", gyo: "GyO Assist", mi: "MI Assist", pedi: "Pedi Assist", psiq: "Psiq Assist", urg: "Urg Assist", geri: "Geri Assist", orl: "ORL Assist", oftalmo: "Oftalmo Assist", radio: "Radio Assist", receta: "Recetario", ritmo: "Ritmo", tyo: "TyO Assist", shared: "Perfil y ajustes compartidos" };
      // Puras: grupo (app) de una clave destino, y plan de restauración sin escribir nada.
      function bkGroup(t) {
        if (t.startsWith("tyo_")) return "tyo";
        const a = t.slice(PREFIX.length).split("_")[0];
        return BK_APP_IDS.indexOf(a) !== -1 ? a : "shared";
      }
      function bkSensitive(k) { return k.indexOf("token") !== -1 || k.indexOf("apikey") !== -1; }
      function bkPlan(data, app, cur) {
        const map = {};
        Object.keys(data || {}).forEach((k) => {
          const t = bkTarget(k, app), v = data[k];
          if (!t || bkSensitive(t) || typeof v !== "string") return;   // tokens y apikey se ignoran siempre
          const c = cur(t);
          map[t] = { key: t, value: v, group: bkGroup(t), state: c === null || c === undefined ? "add" : (c === v ? "same" : "replace") };
        });
        return Object.keys(map).map((k) => map[k]);
      }
      function bkVaultId(raw) { try { const m = JSON.parse(raw); return (m && m.vaultId) || ""; } catch (_) { return ""; } }
      // Escribe con reversa si algo falla (p. ej. QuotaExceededError). Devuelve las claves previas para deshacer.
      function bkRollback(prev) {
        Object.keys(prev).forEach((k) => { try { if (prev[k] === null) localStorage.removeItem(k); else localStorage.setItem(k, prev[k]); } catch (_) {} });
      }
      function bkApply(items) {
        const prev = {};
        try {
          items.forEach((it) => {
            if (it.state === "same") return;
            prev[it.key] = localStorage.getItem(it.key);
            localStorage.setItem(it.key, it.value);
          });
        } catch (e) { bkRollback(prev); return { ok: false, error: e }; }
        return { ok: true, prev };
      }
      let bkUndo = null;     // solo en memoria: se pierde al cerrar la página
      let bkPending = null;
      function bkRefreshUi() { renderGrid(); renderResume(); updateProfileStat(); }
      function bkClose() { $("modal-restore").classList.remove("open"); bkPending = null; }
      function bkReview(payload) {
        const items = bkPlan(payload.data, payload.app, (k) => localStorage.getItem(k));
        if (!items.length) { showToast("El respaldo no trae datos restaurables."); return; }
        const groups = {};
        items.forEach((it) => { (groups[it.group] = groups[it.group] || { rep: [], add: [], same: [] })[it.state === "replace" ? "rep" : it.state].push(it.key); });
        const nChange = items.filter((it) => it.state !== "same").length;
        const d = payload.exportedAt ? new Date(payload.exportedAt) : null;
        const fecha = d && !isNaN(d) ? d.toLocaleString("es-MX") : "desconocida";
        const apps = Object.keys(groups).map((g) => BK_LABELS[g] || g).join(", ");
        $("rv-meta").innerHTML = "<strong>Apps:</strong> " + escapeHtml(apps) + "<br/><strong>Fecha del respaldo:</strong> " + escapeHtml(fecha) + "<br/><strong>Claves:</strong> " + items.length;
        $("rv-groups").innerHTML = Object.keys(groups).map((g) => {
          const o = groups[g], names = o.rep.concat(o.add).map((k) => k.replace(PREFIX, "")).join(", ");
          return '<div class="rv-group"><strong>' + escapeHtml(BK_LABELS[g] || g) + '</strong><div class="rv-badges">'
            + (o.rep.length ? '<span class="rv-badge rep">Se reemplazará: ' + o.rep.length + "</span>" : "")
            + (o.add.length ? '<span class="rv-badge add">Se agregará: ' + o.add.length + "</span>" : "")
            + (o.same.length ? '<span class="rv-badge">Sin cambios: ' + o.same.length + "</span>" : "")
            + "</div>" + (names ? '<div class="rv-keys">' + escapeHtml(names) + "</div>" : "") + "</div>";
        }).join("");
        let warn = "";
        const bv = items.filter((it) => it.key === PREFIX + "receta_boveda")[0];
        if (bv) {
          const curId = bkVaultId(localStorage.getItem(bv.key)), newId = bkVaultId(bv.value);
          if (curId && newId && curId !== newId) warn = '<div class="alert danger"><strong>Atención:</strong> Este respaldo es de otra bóveda del Recetario: si continúas, la bóveda actual y sus recetas se reemplazan y solo se abrirán con la frase del respaldo.</div>';
        }
        if (nChange === 0) warn += '<div class="alert ok">Este respaldo ya coincide con lo que hay en tu teléfono: no hay nada que restaurar.</div>';
        $("rv-warn").innerHTML = warn;
        $("btn-rv-go").disabled = nChange === 0;
        $("btn-rv-go").style.opacity = nChange === 0 ? "0.5" : "";
        bkPending = items;
        $("modal-restore").classList.add("open");
      }
      $("btn-rv-cancel").addEventListener("click", () => { bkClose(); showToast("Restauración cancelada. No se cambió nada."); });
      $("modal-restore").addEventListener("click", (e) => { if (e.target === $("modal-restore")) { bkClose(); showToast("Restauración cancelada. No se cambió nada."); } });
      $("btn-rv-go").addEventListener("click", () => {
        const items = bkPending; if (!items) return;
        const r = bkApply(items);
        bkClose();
        if (!r.ok) { bkRefreshUi(); showToast("No se pudo restaurar (almacenamiento lleno). Se revirtió todo: tus datos siguen igual."); return; }
        bkUndo = { prev: r.prev };
        $("btn-bk-undo").style.display = "";
        bkRefreshUi();
        showActionToast("Respaldo restaurado.", "Deshacer", bkDoUndo);
      });
      function bkDoUndo() {
        if (!bkUndo) return;
        bkRollback(bkUndo.prev); bkUndo = null;
        $("btn-bk-undo").style.display = "none";
        bkRefreshUi();
        showToast("Restauración deshecha: tus datos volvieron a como estaban.");
      }
      $("btn-bk-undo").addEventListener("click", bkDoUndo);
      async function deriveKey(pass, salt, iter) {""")

rep(H, """          Object.entries(payload.data || {}).forEach(([k, v]) => {
            const t = bkTarget(k, payload.app);
            if (t) localStorage.setItem(t, v);
          });
          renderGrid(); renderResume(); updateProfileStat();
          showToast("Respaldo global restaurado.");
        } catch {""",
"""          bkReview(payload);   // v0.8: nada se escribe hasta que el médico pulse «Restaurar»
        } catch {""")

# sw.js
rep("sw.js", '"resident-assist-hub-v0.7"', '"resident-assist-hub-v0.8"')

# e2e
E = "pruebas/e2e_ra.cjs"
rep(E, "'resident-assist-hub-v0.7'", "'resident-assist-hub-v0.8'")
rep(E, "// Resident Assist v0.7:", "// Resident Assist v0.8:")
rep(E, "ok('Hub v0.7 con 15 activas', info.live === '15' && /v0\\.7/.test(info.ver)", "ok('Hub v0.8 con 15 activas', info.live === '15' && /v0\\.8/.test(info.ver)")
rep(E, "  console.log(`\\nResumen: ${pass} bien · ${fail} con falla`);",
r"""  // Hub v0.8: restaurar pide revisión, cancela sin cambios, restaura y se puede deshacer (datos ficticios)
  {
    const rp = await ctx.newPage(); rp.on('pageerror', (e) => errs.push('restaurar: ' + e.message));
    await rp.goto(BASE + '/'); await rp.waitForTimeout(600);
    const bovOrig = await rp.evaluate(() => localStorage.getItem('ra_v1_receta_boveda'));
    await rp.evaluate(() => { localStorage.setItem('ra_v1_orl_prueba_rest', 'ORIGINAL'); localStorage.setItem('ra_v1_proxy_token', 'tok-no-restaurar'); });
    await rp.click('#btn-settings'); await rp.waitForTimeout(300);
    await rp.fill('#bk-pass', 'frase-respaldo-e2e'); await rp.fill('#bk-pass2', 'frase-respaldo-e2e');
    const [dl] = await Promise.all([rp.waitForEvent('download'), rp.click('#btn-bk-export')]);
    const bkPath = require('path').join(require('os').tmpdir(), 'ra-e2e-respaldo.json'); await dl.saveAs(bkPath);
    await rp.evaluate(() => { localStorage.setItem('ra_v1_orl_prueba_rest', 'CAMBIADO'); localStorage.removeItem('ra_v1_proxy_token'); localStorage.setItem('ra_v1_receta_boveda', JSON.stringify({ v: 1, vaultId: 'v_actual_distinta' })); });
    const antes = await ls(rp);
    await rp.setInputFiles('#bk-file', bkPath); await rp.waitForSelector('#modal-restore.open', { timeout: 8000 });
    const rv = await rp.evaluate(() => ({ t: document.getElementById('modal-restore').innerText }));
    ok('Restaurar abre la hoja «Revisar antes de restaurar» con reemplazar/agregar y sin valores', /Revisar antes de restaurar/.test(rv.t) && /Se reemplazar/.test(rv.t) && !/ORIGINAL|CAMBIADO/.test(rv.t), rv.t.slice(0, 200).replace(/\n/g, ' | '));
    ok('Aviso rojo de otra bóveda del Recetario', !bovOrig || /otra bóveda del Recetario/.test(rv.t));
    ok('Antes de pulsar «Restaurar» NADA cambió en localStorage', JSON.stringify(await ls(rp)) === JSON.stringify(antes));
    await rp.click('#btn-rv-cancel'); await rp.waitForTimeout(200);
    ok('Cancelar no cambia nada', JSON.stringify(await ls(rp)) === JSON.stringify(antes) && !(await rp.evaluate(() => document.getElementById('modal-restore').classList.contains('open'))));
    await rp.setInputFiles('#bk-file', bkPath); await rp.waitForSelector('#modal-restore.open', { timeout: 8000 });
    await rp.click('#btn-rv-go'); await rp.waitForTimeout(300);
    const des = await ls(rp);
    ok('Restaurar escribe los valores del respaldo', des.ra_v1_orl_prueba_rest === 'ORIGINAL');
    ok('Nunca se restauran tokens ni apikey', !('ra_v1_proxy_token' in des));
    ok('El toast ofrece «Deshacer»', await rp.evaluate(() => !!document.querySelector('#toast .toast-act')));
    await rp.click('#toast .toast-act'); await rp.waitForTimeout(200);
    const und = await ls(rp);
    ok('Deshacer devuelve exactamente los valores previos', und.ra_v1_orl_prueba_rest === 'CAMBIADO' && JSON.stringify(und) === JSON.stringify(antes));
    await rp.evaluate(() => { localStorage.removeItem('ra_v1_orl_prueba_rest'); });
    await rp.evaluate((b) => { if (b === null) localStorage.removeItem('ra_v1_receta_boveda'); else localStorage.setItem('ra_v1_receta_boveda', b); }, bovOrig);
    await rp.close();
  }
  console.log(`\nResumen: ${pass} bien · ${fail} con falla`);""")

# docs
rep("CLAUDE.md", "- **Hub v0.7 (raíz):**", "- **Hub v0.8 (raíz):**")
rep("README.md", "(`residentassist.app`) — v0.7", "(`residentassist.app`) — v0.8")
rep("README.md", "- El respaldo del Hub incluye todo (`ra_v1_*` y `tyo_*`). Ninguno lleva tokens ni claves de API.",
    "- El respaldo del Hub incluye todo (`ra_v1_*` y `tyo_*`). Ninguno lleva tokens ni claves de API. Desde el Hub v0.8, restaurar abre una hoja «Revisar antes de restaurar» (qué se reemplaza o agrega, sin mostrar valores), avisa si el respaldo es de otra bóveda del Recetario y permite «Deshacer» mientras la página siga abierta.")
rep("docs/Resident-Assist-plan.md", "Pendiente v1.4 (agenda) y afinar los puntos `POR PRECISAR` del catálogo en consulta.",
    "~~**Hub v0.8**~~ hecho (4 dic 2026: restaurar respaldo pide revisión antes de escribir, avisa de bóveda distinta del Recetario, revierte si falla `setItem` y ofrece «Deshacer» en memoria). Pendiente v1.4 (agenda) y afinar los puntos `POR PRECISAR` del catálogo en consulta.")
rep("docs/PLAN-RECETARIO.md", "1. **Restaurar desde el Hub sobreescribe sin preguntar.** El AAD por bóveda detecta la mezcla; la protección en el Hub va en una versión aparte.",
    "1. ~~**Restaurar desde el Hub sobreescribe sin preguntar.**~~ Resuelto en Hub v0.8: hoja «Revisar antes de restaurar», aviso rojo si el respaldo trae otra bóveda, reversa si falla el guardado y «Deshacer» en memoria. El AAD por bóveda sigue detectando la mezcla.")

for p, t in files.items():
    with io.open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f: f.write(t.replace(LF, CRLF) if crlf[p] else t)
print("OK", ", ".join(sorted(files)))
