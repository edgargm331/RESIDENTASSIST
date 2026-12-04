#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.5.4: anonimizado estricto (RACore 1.1, perfil ra-estricto) antes de la IA.
1. Carga core/ra-core-1.1.js (sw.js: CACHE_NAME mg-assist-v1.5.4 y el nucleo 1.1 en la instalacion atomica).
2. Todo envio a la IA pasa por un solo punto: callAiBridge -> aiGuard -> RAC.pii.prepareForAi(partes, {profile:"ra-estricto", known}).
   known = ficha activa + su historia clinica (nombre, folio, cama/exp, fnac, telefono/curp si existen).
   Si ok=false o blocked=true no se envia nada.
3. Vista previa obligatoria (hoja modal) con el texto exacto redactado, redacciones y avisos; Enviar / Cancelar.
4. Se quita el "confirma si es falso positivo" de Pulir con IA: ya no se envia con un identificador fuerte.
5. Falla cerrada: sin nucleo o sin prepareForAi -> "Recarga con internet para usar esta funcion.".
6. Fotos (Vision): sin cambio; su texto fijo tambien pasa por prepareForAi (callAiBridge).
Pruebas 53 -> 57. Sin cambios de dosis, claves de localStorage ni contrato con el puente.
Uso: patch_mg_v1.5.4.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


d = Doc("apps/mg/index.html")
rep = d.rep

# ---- versión y contador (53 -> 57)
rep('MG Assist v1.5.3 · Tema "Base44"', 'MG Assist v1.5.4 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.5.3</span>', '<span class="spec-pill">MG · v1.5.4</span>')
rep('<strong>MG Assist v1.5.3</strong>', '<strong>MG Assist v1.5.4</strong>')
rep('Ajustes · MG Assist v1.5.3', 'Ajustes · MG Assist v1.5.4')
rep('Autodiagnóstico determinístico (53 pruebas)', 'Autodiagnóstico determinístico (57 pruebas)')
rep('Ejecutar pruebas (53)', 'Ejecutar pruebas (57)')
rep('RESPALDO CIFRADO AES-GCM & 53 PRUEBAS', 'RESPALDO CIFRADO AES-GCM & 57 PRUEBAS')
rep('// 53 Pruebas Determinísticas Reales', '// 57 Pruebas Determinísticas Reales')
rep('specialty: "mg", version: "1.5.3", prefix', 'specialty: "mg", version: "1.5.4", prefix')

# ---- núcleo 1.1
rep('<script src="../../core/ra-core-1.0.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>')

# ---- CSS de la vista previa
rep("""    .modal-backdrop.open { display: flex; }
""", """    .modal-backdrop.open { display: flex; }
    .ai-prev-text { white-space: pre-wrap; word-break: break-word; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; background: var(--tint-1); border: 1px solid var(--line-2); border-radius: 14px; padding: 12px; max-height: 38vh; overflow-y: auto; margin: 0; color: var(--text); }
    .ai-mark { background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); border-radius: 6px; padding: 0 3px; font-weight: 700; }
    .ai-prev-list { margin: 6px 0 0; padding-left: 18px; font-size: 13px; color: var(--text-2); }
""")

# ---- hoja modal de vista previa
rep("""  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD ANTES DE ANALIZAR (cero alert/confirm nativo) -->
""", """  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (v1.5.4, anonimizado estricto; cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-ai-preview">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ai-preview-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="ai-preview-title"><svg class="ic gold"><use href="#i-shield"/></svg> Esto es lo que va a la IA</h3><button type="button" class="icon-round" id="btn-close-ai-preview" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="ai-preview-body"></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-ai-preview-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-ai-preview-send">Enviar</button>
      </div>
    </div>
  </div>

  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD ANTES DE ANALIZAR (cero alert/confirm nativo) -->
""")

# ---- funciones nuevas (después de detectPii)
rep("""        try { return RAC.pii.detect(text, "mg"); } catch (_) { return noVerificado(); }
      }
""", r"""        try { return RAC.pii.detect(text, "mg"); } catch (_) { return noVerificado(); }
      }

      /* v1.5.4 · Anonimizado estricto (RACore 1.1, perfil ra-estricto). TODO texto que sale a la IA pasa por aiGuard (desde callAiBridge).
         known = lo que se sabe de la ficha activa y de su historia clínica (solo local); nunca se manda. */
      function aiKnown() {
        const k = { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
        const add = (a, v) => { v = String(v == null ? "" : v).trim(); if (v) a.push(v); };
        const f = getActiveFicha();
        if (f) { add(k.nombre, f.nombre); add(k.folio, f.folio); add(k.fnac, f.fnac); }
        const nf = $("nota-folio"); if (nf) add(k.folio, nf.value);
        try {
          const hc = f ? hcLeerMapa()[f.id] : null, id = hc && hc.identificacion;
          if (id) {
            add(k.nombre, id.nombre); add(k.folio, id.folio); add(k.fnac, id.fnac);
            const ext = id.extendida;
            if (ext && typeof ext === "object") { add(k.telefono, ext.telefono); add(k.curp, ext.curp); }
          }
        } catch (_) {}
        return k;
      }
      /* Devuelve el resultado de prepareForAi, o null si no hay núcleo 1.1 (falla cerrada). */
      function aiPrepare(partes) {
        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") return null;
        try { return RAC.pii.prepareForAi(partes, { profile: "ra-estricto", known: aiKnown() }); }
        catch (_) { return { ok: false, blocked: true, text: [], redactions: [], blockReasons: ["error"], warnings: [] }; }
      }
      const AI_BLOQUEO_MSG = "Quedó un dato que identifica al paciente: corrige el texto.";
      /* Único punto de salida: limpia prompt, contents[].parts[].text y systemInstruction; si algo falla o bloquea, lanza y no hay fetch. */
      function aiGuard(args) {
        const out = { prompt: args.prompt, systemInstruction: args.systemInstruction, contents: args.contents };
        const strs = [], sets = [];
        const take = (v, set) => { if (typeof v === "string") { strs.push(v); sets.push(set); } };
        take(args.prompt, (v) => { out.prompt = v; });
        take(args.systemInstruction, (v) => { out.systemInstruction = v; });
        if (Array.isArray(args.contents)) {
          out.contents = args.contents.map((c) => Object.assign({}, c, { parts: Array.isArray(c && c.parts) ? c.parts.map((p) => Object.assign({}, p)) : c && c.parts }));
          out.contents.forEach((c) => { if (Array.isArray(c.parts)) c.parts.forEach((p) => take(p.text, (v) => { p.text = v; })); });
        }
        const r = aiPrepare(strs);
        if (!r) raNeedCore();
        if (!r.ok || r.blocked) { showToast(AI_BLOQUEO_MSG); throw new Error(AI_BLOQUEO_MSG); }
        sets.forEach((s, i) => s(r.text[i]));
        return out;
      }
      /* Resalta marcas [CURP], [TEL]… y las iniciales (J.P.L.) en el texto YA escapado. */
      function aiMarcar(txt) {
        return escapeHtml(txt).replace(/\[[A-Z]+\]/g, '<mark class="ai-mark">$&</mark>').replace(/(^|[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ])((?:[A-ZÁÉÍÓÚÜÑ]\.){2,})/g, '$1<mark class="ai-mark">$2</mark>');
      }
      /* Hoja «Esto es lo que va a la IA». Resuelve true solo con «Enviar»; si el resultado está bloqueado no hay botón Enviar. */
      function aiPreview(r) {
        return new Promise((resolve) => {
          const m = $("modal-ai-preview"), body = $("ai-preview-body"), send = $("btn-ai-preview-send"), cancel = $("btn-ai-preview-cancel"), x = $("btn-close-ai-preview");
          const bloq = !r || r.blocked || !r.ok;
          let h = "";
          if (bloq) {
            const why = ((r && r.blockReasons) || []).map((s) => escapeHtml(s)).join(", ");
            h += '<div class="alert danger"><strong>' + escapeHtml(AI_BLOQUEO_MSG) + "</strong>" + (why ? "<br>Motivo: " + why + "." : "") + " No se envió nada.</div>";
          } else {
            h += '<p class="cfg-help">Revisa el texto exacto, ya redactado. Los datos marcados se cambiaron antes de salir; el nombre, el folio y la línea «Elabora» no viajan.</p>';
            h += '<div class="mini-label">Texto que se enviará</div><pre class="ai-prev-text" id="ai-preview-text">' + aiMarcar((r.text || []).join("\n\n")) + "</pre>";
            const reds = (r.redactions || []).filter((z) => z && z.count > 0);
            h += '<div class="mini-label">Redacciones (' + reds.length + ")</div>";
            h += reds.length ? '<ul class="ai-prev-list">' + reds.map((z) => "<li>" + escapeHtml(z.tipo) + " → " + escapeHtml(z.marca) + " × " + escapeHtml(z.count) + "</li>").join("") + "</ul>" : '<p class="cfg-help">Ninguna: el texto no tenía datos que identifiquen al paciente.</p>';
            const ws = r.warnings || [];
            if (ws.length) h += '<div class="mini-label">Avisos</div><div class="alert warn">Revisa por si es un dato personal que no se pudo confirmar:<ul class="ai-prev-list">' + ws.map((w) => "<li>" + escapeHtml(w.tipo) + (w.muestra ? ": «" + escapeHtml(w.muestra) + "»" : "") + "</li>").join("") + "</ul></div>";
          }
          body.innerHTML = h;
          send.style.display = bloq ? "none" : "";
          cancel.textContent = bloq ? "Entendido" : "Cancelar";
          m.classList.add("open");
          const done = (v) => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; resolve(v); };
          send.onclick = () => done(true); cancel.onclick = () => done(false); x.onclick = () => done(false);
        });
      }
""")

# ---- callAiBridge pasa por aiGuard
rep("""        if (!RAC) raNeedCore(); /* nada sale sin el núcleo (ni al puente ni a la API directa) */
        const mode =""", """        if (!RAC) raNeedCore(); /* nada sale sin el núcleo (ni al puente ni a la API directa) */
        ({ prompt, contents, systemInstruction } = aiGuard({ prompt, contents, systemInstruction })); /* v1.5.4: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */
        const mode =""")

# ---- Pulir con IA: sin "falso positivo"; vista previa obligatoria
rep("""        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();
        const baseAi = stripForAi(base, [$("nota-folio").value, getActiveFicha()?.folio]); /* sin folio ni línea Elabora */
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const pii = detectPii(baseAi);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length) {
          const ok = await appConfirm("Posibles datos personales (LFPDPPP)", "Se detectó " + pii.join(", ") + ". Bórralos antes de enviar a IA o confirma si es falso positivo.");
          if (!ok) return;
        }
        $("btn-format-ai").disabled = true;""".replace("\\\\t", "\\t"), """        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const prep = aiPrepare([base]); /* v1.5.4: ra-estricto; con un identificador fuerte no hay envío (ya no existe «falso positivo») */
        if (!prep) { showToast(RA_CORE_MSG); return; }
        if (!(await aiPreview(prep))) return; /* vista previa obligatoria: «Esto es lo que va a la IA» */
        const baseAi = prep.text[0];
        $("btn-format-ai").disabled = true;""")

# ---- pruebas nuevas
NUEVAS = r'''          ["v1.5.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt, contents y systemInstruction)", () => {
            const sF = fichas, sA = activeFichaId, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              fichas = [{ id: "ra-test-sent", nombre: "Zzhc Centinela Prueba", folio: "EXP-99887", edad: "40", sexo: "M" }]; activeFichaId = "ra-test-sent";
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TA 120/80";
              callAiBridge({ prompt: t }).catch(() => {});
              callAiBridge({ contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: "Nota de " + t }).catch(() => {});
              const todo = bodies.join("|").toLowerCase();
              return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) && bodies[0].indexOf("TA 120/80") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
            } finally {
              fichas = sF; activeFichaId = sA; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
            const realFetch = window.fetch, bodies = [], bloq = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              ["Familiar al 55 00 00 00 00, TA 120/80", "12345678901234"].forEach((t) => {
                const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
                callAiBridge({ prompt: t }).catch(() => {});
              });
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
              const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
              return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
            } finally {
              window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar» llega intacto y la vista previa escapa el HTML", () => {
            const realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar";
              const r = aiPrepare([t]);
              callAiBridge({ prompt: t }).catch(() => {});
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
              const html = $("ai-preview-body").innerHTML, esc = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
              return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && esc;
            } finally {
              window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
            const sv = RAC, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              RAC = null;
              const a = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, stripForAi: sv.pii.stripForAi } };
              const b = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              const toastB = $("toast").textContent;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
              const c = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
                Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }]
'''
rep("""          }]
        ];
        let ok = 0; const fails = [];""", """          }],
""" + NUEVAS + """        ];
        let ok = 0; const fails = [];""")
d.save()

# ---- sw.js
s = Doc("apps/mg/sw.js")
s.rep("MG Assist v1.5.3 (Núcleo", "MG Assist v1.5.4 (Núcleo")
s.rep('const CACHE_NAME = "mg-assist-v1.5.3";', 'const CACHE_NAME = "mg-assist-v1.5.4";')
s.rep('"../../core/ra-core-1.0.js"]', '"../../core/ra-core-1.1.js"]')
s.save()

# ---- Hub
h = Doc("index.html")
h.rep('appName: "MG Assist",\n          version: "v1.5.3",', 'appName: "MG Assist",\n          version: "v1.5.4",')
h.rep('"Historia clínica NOM-004", "53 pruebas"]', '"Historia clínica NOM-004", "Anonimizado estricto IA", "57 pruebas"]')
h.save()

r = Doc("README.md")
r.rep("mg/    MG Assist v1.5.3  (53 pruebas)", "mg/    MG Assist v1.5.4  (57 pruebas)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.5.3 | 53 |", "| mg | MG Assist | v1.5.4 | 57 |")
c.save()

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.5.3 (53 pruebas, historia clínica NOM-004: firma importada preservada, talla/IMC validados, etiquetas claras y liberación de URL)",
       "v1.5.4 (57 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1: vista previa «Esto es lo que va a la IA», sin «falso positivo» y falla cerrada; historia clínica NOM-004)")
pl.rep("MG 53/53 (v1.5.3, núcleo RACore 1.0, historia clínica NOM-004)",
       "MG 57/57 (v1.5.4, núcleo RACore 1.1, anonimizado estricto, historia clínica NOM-004)")
pl.save()

# ---- e2e
e = Doc("pruebas/e2e_ra.cjs")
e.rep("mg-assist-v1.5.3", "mg-assist-v1.5.4", count=3)
e.rep("MG: la caché mg-assist-v1.5.4 contiene /core/ra-core-1.0.js', mgCore.includes('/core/ra-core-1.0.js')",
      "MG: la caché mg-assist-v1.5.4 contiene /core/ra-core-1.1.js', mgCore.includes('/core/ra-core-1.1.js')")
e.rep("""  await mg.fill('#ficha-nombre', 'Juana Mg Uno'); await mg.click('#btn-ficha-guardar'); await mg.waitForTimeout(250);
""", """  await mg.fill('#ficha-nombre', 'Juana Mg Uno'); await mg.fill('#ficha-folio', 'EXP-77123'); await mg.click('#btn-ficha-guardar'); await mg.waitForTimeout(250);
  // MG v1.5.4 (anonimizado estricto): con el puente local, el POST real no lleva nombre, CURP, teléfono ni folio; hay vista previa
  const mgPosts = []; mg.on('request', (q) => { if (q.method() === 'POST' && q.url().startsWith(PUENTE)) mgPosts.push(q.postData() || ''); });
  await mg.evaluate(() => { const t = document.getElementById('nota-input'); t.value = 'Paciente Juana Mg Uno, Exp. EXP-77123, CURP XEXX010101MNEXXXA4, tel 449 000 00 00. Dolor lumbar, TA 120/80'; t.dispatchEvent(new Event('input', { bubbles: true })); document.getElementById('btn-format-local').click(); });
  await mg.evaluate(() => document.getElementById('btn-format-ai').click());
  await mg.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const mgPrev = await mg.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('MG v1.5.4: la vista previa «Esto es lo que va a la IA» se abre antes de enviar y no hay POST aún', mgPrev.open && /\\[CURP\\]/.test(mgPrev.txt) && mgPosts.length === 0, mgPrev.txt.slice(0, 160));
  await mg.evaluate(() => document.getElementById('btn-ai-preview-send').click()); await mg.waitForTimeout(1500);
  ok('MG v1.5.4: el POST al puente no lleva nombre, CURP, teléfono ni folio', mgPosts.length >= 1 && !mgPosts.some((p) => /juana|mg uno|xexx0101|449 ?000|4490000000|77123/i.test(p)), mgPosts.map((p) => p.slice(0, 200)).join(' || '));
  await mg.evaluate(() => { document.getElementById('modal-ai-diff').classList.remove('open'); });
""")
e.save()
print("mg v1.5.4 aplicado")
