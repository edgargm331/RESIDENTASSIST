#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase 6a (Plantilla A): lleva RACore 1.1 (perfil ra-estricto + vista previa «Esto es lo que va a la IA»)
a cx (v1.7), gyo (v1.6), mi (v1.6), pedi (v1.6), orl (v1.2), oftalmo (v1.2) y radio (v1.2).
Actualiza sw.js, Hub (index.html), docs y pruebas/e2e_ra.cjs.
Uso: patch_fase6_plantillaA_racore11.py <repo residentassist>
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


MODAL_CSS = """    .modal-backdrop.open { display: flex; }
    .ai-prev-text { white-space: pre-wrap; word-break: break-word; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; background: var(--tint-1); border: 1px solid var(--line-2); border-radius: 14px; padding: 12px; max-height: 38vh; overflow-y: auto; margin: 0; color: var(--text); }
    .ai-mark { background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); border-radius: 6px; padding: 0 3px; font-weight: 700; }
    .ai-prev-list { margin: 6px 0 0; padding-left: 18px; font-size: 13px; color: var(--text-2); }"""

MODAL_HTML = """  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (anonimizado estricto RACore 1.1; cero alert/confirm nativo) -->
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

  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD ANTES DE ANALIZAR (cero alert/confirm nativo) -->"""

AI_CORE_HELPERS_WITH_PREVIEW = r"""      /* Anonimizado estricto (RACore 1.1, perfil ra-estricto). TODO texto que sale a la IA pasa por aiGuard (desde callAiBridge). */
      function aiKnown() {
        const k = { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
        const add = (a, v) => { v = String(v == null ? "" : v).trim(); if (v) a.push(v); };
        const f = getActiveFicha();
        if (f) { add(k.nombre, f.nombre); add(k.folio, f.folio); add(k.fnac, f.fnac); }
        const nf = $("nota-folio"); if (nf) add(k.folio, nf.value);
        return k;
      }
      function aiPrepare(partes) {
        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") return null;
        try { return RAC.pii.prepareForAi(partes, { profile: "ra-estricto", known: aiKnown() }); }
        catch (_) { return { ok: false, blocked: true, text: [], redactions: [], blockReasons: ["error"], warnings: [] }; }
      }
      const AI_BLOQUEO_MSG = "Quedó un dato que identifica al paciente: corrige el texto.";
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
      function aiMarcar(txt) {
        return escapeHtml(txt).replace(/\[[A-Z]+\]/g, '<mark class="ai-mark">$&</mark>').replace(/(^|[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ])((?:[A-ZÁÉÍÓÚÜÑ]\.){2,})/g, '$1<mark class="ai-mark">$2</mark>');
      }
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
      }"""

def tests_with_preview(ver):
    return rf'''          ["v{ver}: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt, contents y systemInstruction)", () => {{
            const sF = fichas, sA = activeFichaId, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {{
              fichas = [{{ id: "ra-test-sent", nombre: "Zzhc Centinela Prueba", folio: "EXP-99887", edad: "40", sexo: "M" }}]; activeFichaId = "ra-test-sent";
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => {{ bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); }};
              const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TA 120/80";
              callAiBridge({{ prompt: t }}).catch(() => {{}});
              callAiBridge({{ contents: [{{ role: "user", parts: [{{ text: t }}] }}], systemInstruction: "Nota de " + t }}).catch(() => {{}});
              const todo = bodies.join("|").toLowerCase();
              return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) && bodies[0].indexOf("TA 120/80") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
            }} finally {{
              fichas = sF; activeFichaId = sA; window.fetch = realFetch;
              kk.forEach((k, i) => {{ if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }});
            }}
          }}],
          ["v{ver}: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {{
            const realFetch = window.fetch, bodies = [], bloq = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {{
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => {{ bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); }};
              ["Familiar al 55 00 00 00 00, TA 120/80", "12345678901234"].forEach((t) => {{
                const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
                callAiBridge({{ prompt: t }}).catch(() => {{}});
              }});
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
              const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
              return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
            }} finally {{
              window.fetch = realFetch;
              kk.forEach((k, i) => {{ if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }});
            }}
          }}],
          ["v{ver}: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar» llega intacto y la vista previa escapa el HTML", () => {{
            const realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {{
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => {{ bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); }};
              const t = "TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar";
              const r = aiPrepare([t]);
              callAiBridge({{ prompt: t }}).catch(() => {{}});
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
              const html = $("ai-preview-body").innerHTML, esc = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
              return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && esc;
            }} finally {{
              window.fetch = realFetch;
              kk.forEach((k, i) => {{ if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }});
            }}
          }}],
          ["v{ver}: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {{
            const sv = RAC, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {{
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => {{ bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); }};
              RAC = null;
              const a = aiPrepare(["TA 120/80"]); callAiBridge({{ prompt: "TA 120/80" }}).catch(() => {{}});
              RAC = {{ keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: {{ detect: sv.pii.detect, stripForAi: sv.pii.stripForAi }} }};
              const b = aiPrepare(["TA 120/80"]); callAiBridge({{ prompt: "TA 120/80" }}).catch(() => {{}});
              const toastB = $("toast").textContent;
              RAC = {{ keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: {{ prepareForAi() {{ throw new Error("falla"); }} }} }};
              const c = aiPrepare(["TA 120/80"]); callAiBridge({{ prompt: "TA 120/80" }}).catch(() => {{}});
              return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
                Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
            }} finally {{
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => {{ if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }});
            }}
          }}]'''


# ============================================================ 6 apps con editor de notas
NOTE_APPS = [
    dict(id="cx", name="Cx Assist", pill="CX", old_v="1.6", new_v="1.7", old_n=44, new_n=48, pii_prof="a4",
         cmt_tests="// 44 Pruebas Determinísticas Quirúrgicas", new_cmt_tests="// 48 Pruebas Determinísticas Quirúrgicas",
         sw_hdr="Cx Assist v1.6", new_sw_hdr="Cx Assist v1.7"),
    dict(id="gyo", name="GyO Assist", pill="GyO", old_v="1.5", new_v="1.6", old_n=45, new_n=49, pii_prof="a4",
         cmt_tests="// 45 Pruebas Determinísticas Obstétricas / Ginecológicas", new_cmt_tests="// 49 Pruebas Determinísticas Obstétricas / Ginecológicas",
         sw_hdr="GyO Assist v1.5", new_sw_hdr="GyO Assist v1.6"),
    dict(id="mi", name="MI Assist", pill="MI", old_v="1.5", new_v="1.6", old_n=47, new_n=51, pii_prof="a4",
         cmt_tests="// 47 Pruebas Determinísticas de Medicina Interna", new_cmt_tests="// 51 Pruebas Determinísticas de Medicina Interna",
         sw_hdr="MI Assist v1.5", new_sw_hdr="MI Assist v1.6"),
    dict(id="pedi", name="Pedi Assist", pill="PEDI", old_v="1.5", new_v="1.6", old_n=49, new_n=53, pii_prof="a4",
         cmt_tests="// 49 Pruebas Determinísticas Pediátricas", new_cmt_tests="// 53 Pruebas Determinísticas Pediátricas",
         sw_hdr="Pedi Assist v1.5", new_sw_hdr="Pedi Assist v1.6"),
    dict(id="orl", name="ORL Assist", pill="ORL", old_v="1.1", new_v="1.2", old_n=63, new_n=67, pii_prof="orl-legacy",
         cmt_tests="// 63 Pruebas Determinísticas Reales", new_cmt_tests="// 67 Pruebas Determinísticas Reales",
         sw_hdr="ORL Assist v1.1", new_sw_hdr="ORL Assist v1.2"),
    dict(id="oftalmo", name="Oftalmo Assist", pill=None, old_v="1.1", new_v="1.2", old_n=61, new_n=65, pii_prof="oftalmo",
         cmt_tests="// Autodiagnóstico determinístico (61 pruebas reales)", new_cmt_tests="// Autodiagnóstico determinístico (65 pruebas reales)",
         sw_hdr="Oftalmo Assist v1.1", new_sw_hdr="Oftalmo Assist v1.2"),
]

for cfg in NOTE_APPS:
    aid = cfg["id"]
    ov, nv = cfg["old_v"], cfg["new_v"]
    on, nn = cfg["old_n"], cfg["new_n"]
    d = Doc(f"apps/{aid}/index.html")
    rep = d.rep

    rep(f'{cfg["name"]} v{ov} · Tema "Base44"', f'{cfg["name"]} v{nv} · Tema "Base44"')
    if cfg["pill"]:
        rep(f'<span class="spec-pill">{cfg["pill"]} · v{ov}</span>', f'<span class="spec-pill">{cfg["pill"]} · v{nv}</span>')
    else:
        rep(f'<span class="spec-pill">v{ov}</span>', f'<span class="spec-pill">v{nv}</span>')
    rep(f'<strong>{cfg["name"]} v{ov}</strong>', f'<strong>{cfg["name"]} v{nv}</strong>')
    rep(f'Ajustes · {cfg["name"]} v{ov}', f'Ajustes · {cfg["name"]} v{nv}')
    rep(f'Autodiagnóstico determinístico ({on} pruebas)', f'Autodiagnóstico determinístico ({nn} pruebas)')
    rep(f'Ejecutar pruebas ({on})', f'Ejecutar pruebas ({nn})')
    aes_lbl = "RESPALDO CIFRADO AES-GCM" if aid in ("orl", "oftalmo") else "RESPALDO AES-GCM"
    rep(f'{aes_lbl} & {on} PRUEBAS', f'{aes_lbl} & {nn} PRUEBAS')
    rep(cfg["cmt_tests"], cfg["new_cmt_tests"])
    rep(f'version: "{ov}", prefix: "ra_v1_"', f'version: "{nv}", prefix: "ra_v1_"')

    if aid == "oftalmo":
        rep('CACHE_NAME oftalmo-assist-v1.1', 'CACHE_NAME oftalmo-assist-v1.2')
        rep('["Versión 1.1 y contador de pruebas coherente en título, botón, encabezado y ajustes"',
            '["Versión 1.2 y contador de pruebas coherente en título, botón, encabezado y ajustes"')
        rep('APP_META.version === "1.1"', 'APP_META.version === "1.2"')
        rep('indexOf("v1.1") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.1")',
            'indexOf("v1.2") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.2")')

    rep('<script src="../../core/ra-core-1.0.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>')
    rep('    .modal-backdrop.open { display: flex; }', MODAL_CSS)
    rep('  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD ANTES DE ANALIZAR (cero alert/confirm nativo) -->', MODAL_HTML)

    rep(f'''        try {{ return RAC.pii.detect(text, "{cfg["pii_prof"]}"); }} catch (_) {{ return noVerificado(); }}
      }}''',
        f'''        try {{ return RAC.pii.detect(text, "{cfg["pii_prof"]}"); }} catch (_) {{ return noVerificado(); }}
      }}

{AI_CORE_HELPERS_WITH_PREVIEW}''')

    # callAiBridge -> aiGuard
    if aid in ("orl", "oftalmo"):
        rep('''      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";''',
            f'''      async function callAiBridge({{ task = "texto", prompt, contents, systemInstruction }}) {{
        if (!RAC) raNeedCore();
        ({{ prompt, contents, systemInstruction }} = aiGuard({{ prompt, contents, systemInstruction }})); /* v{nv}: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";''')
    else:
        rep('''      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";''',
            f'''      async function callAiBridge({{ task = "texto", prompt, contents, systemInstruction }}) {{
        if (!RAC) raNeedCore();
        ({{ prompt, contents, systemInstruction }} = aiGuard({{ prompt, contents, systemInstruction }})); /* v{nv}: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";''')

    # btn-format-ai
    if aid in ("cx", "gyo", "mi", "pedi"):
        rep('''        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();
        const baseAi = stripForAi(base, [$("nota-folio").value, getActiveFicha()?.folio]); /* sin folio ni línea Elabora */
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const pii = detectPii(baseAi);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length && !await appConfirm("Posibles datos personales (LFPDPPP)", "Se detectó " + pii.join(", ") + ". ¿Continuar?")) return;
        $("btn-format-ai").disabled = true;''',
            f'''        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") {{ showToast(RA_CORE_MSG); return; }}
        const base = $("nota-output").value.trim() || buildNom004Note();
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const prep = aiPrepare([base]); /* v{nv}: ra-estricto; sin falso positivo en identificadores fuertes */
        if (!prep) {{ showToast(RA_CORE_MSG); return; }}
        if (!(await aiPreview(prep))) return; /* vista previa obligatoria: «Esto es lo que va a la IA» */
        const baseAi = prep.text[0];
        $("btn-format-ai").disabled = true;''')
    elif aid == "orl":
        rep('''        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();
        const aiText = stripForAi(base, $("nota-folio").value);
        aiElabora = base.split("\\n").filter((l) => l.indexOf("Elabora:") === 0).join("\\n");
        const pii = detectPii(aiText);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length) {
          const ok = await appConfirm("Posibles datos personales (LFPDPPP)", "Se detectó " + pii.join(", ") + ". Bórralos antes de enviar a IA o confirma si es falso positivo.");
          if (!ok) return;
        }
        $("btn-format-ai").disabled = true;''',
            f'''        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") {{ showToast(RA_CORE_MSG); return; }}
        const base = $("nota-output").value.trim() || buildNom004Note();
        aiElabora = base.split("\\n").filter((l) => l.indexOf("Elabora:") === 0).join("\\n");
        const prep = aiPrepare([base]); /* v{nv}: ra-estricto; sin falso positivo en identificadores fuertes */
        if (!prep) {{ showToast(RA_CORE_MSG); return; }}
        if (!(await aiPreview(prep))) return; /* vista previa obligatoria: «Esto es lo que va a la IA» */
        const aiText = prep.text[0];
        $("btn-format-ai").disabled = true;''')
    elif aid == "oftalmo":
        rep('''        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();
        const baseAi = stripForAi(base, [$("nota-folio").value, getActiveFicha()?.folio]); /* a la IA: sin folio ni Elabora/Unidad/Céd. */
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const pii = detectPii(baseAi);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length) {
          const ok = await appConfirm("Posibles datos personales (LFPDPPP)", "Se detectó " + pii.join(", ") + ". Bórralos antes de enviar a IA o confirma si es falso positivo.");
          if (!ok) return;
        }
        $("btn-format-ai").disabled = true;''',
            f'''        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") {{ showToast(RA_CORE_MSG); return; }}
        const base = $("nota-output").value.trim() || buildNom004Note();
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const prep = aiPrepare([base]); /* v{nv}: ra-estricto; sin falso positivo en identificadores fuertes */
        if (!prep) {{ showToast(RA_CORE_MSG); return; }}
        if (!(await aiPreview(prep))) return; /* vista previa obligatoria: «Esto es lo que va a la IA» */
        const baseAi = prep.text[0];
        $("btn-format-ai").disabled = true;''')

    # 4 pruebas nuevas al final
    rep('''          }]
        ];
        let ok = 0; const fails = [];''',
        '''          }],
''' + tests_with_preview(nv) + '''
        ];
        let ok = 0; const fails = [];''')
    d.save()

    sw = Doc(f"apps/{aid}/sw.js")
    sw.rep(cfg["sw_hdr"], cfg["new_sw_hdr"])
    sw.rep(f'const CACHE_NAME = "{aid}-assist-v{ov}";', f'const CACHE_NAME = "{aid}-assist-v{nv}";')
    sw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
    sw.save()


# ============================================================ Radio v1.1 -> v1.2 (solo Vision IA, +3 pruebas = 52)
rd = Doc("apps/radio/index.html")
rrep = rd.rep
rrep('Radio Assist v1.1 · Tema "Base44"', 'Radio Assist v1.2 · Tema "Base44"')
rrep('<span class="spec-pill">RAD · v1.1</span>', '<span class="spec-pill">RAD · v1.2</span>')
rrep('<strong>Radio Assist v1.1</strong>', '<strong>Radio Assist v1.2</strong>')
rrep('Ajustes · Radio Assist v1.1', 'Ajustes · Radio Assist v1.2')
rrep('Autodiagnóstico determinístico (49 pruebas)', 'Autodiagnóstico determinístico (52 pruebas)')
rrep('Ejecutar pruebas (49)', 'Ejecutar pruebas (52)')
rrep('RESPALDO CIFRADO AES-GCM & 49 PRUEBAS', 'RESPALDO CIFRADO AES-GCM & 52 PRUEBAS')
rrep('// 49 Pruebas Determinísticas Reales', '// 52 Pruebas Determinísticas Reales')
rrep('version: "1.1", prefix: "ra_v1_"', 'version: "1.2", prefix: "ra_v1_"')
rrep('<script src="../../core/ra-core-1.0.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>')

RADIO_HELPERS = r"""      function aiKnown() {
        const k = { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
        const add = (a, v) => { v = String(v == null ? "" : v).trim(); if (v) a.push(v); };
        const f = getActiveFicha();
        if (f) { add(k.nombre, f.nombre); add(k.folio, f.folio); add(k.fnac, f.fnac); }
        return k;
      }
      function aiPrepare(partes) {
        if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") return null;
        try { return RAC.pii.prepareForAi(partes, { profile: "ra-estricto", known: aiKnown() }); }
        catch (_) { return { ok: false, blocked: true, text: [], redactions: [], blockReasons: ["error"], warnings: [] }; }
      }
      const AI_BLOQUEO_MSG = "Quedó un dato que identifica al paciente: corrige el texto.";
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
      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();
        ({ prompt, contents, systemInstruction } = aiGuard({ prompt, contents, systemInstruction }));"""

rrep('''      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();''', RADIO_HELPERS)

RADIO_TESTS = r'''          ["v1.2: centinela — si entra nombre, folio, CURP o teléfono en prompt/contents/systemInstruction, aiGuard lo redacta antes del fetch y visionPrompt pasa limpio", () => {
            const sF = fichas, sA = activeFichaId, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              fichas = [{ id: "ra-test-sent", nombre: "Zzhc Centinela Prueba", folio: "EXP-99887", edad: "40", sexo: "M" }]; activeFichaId = "ra-test-sent";
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TC tórax";
              callAiBridge({ task: "radiografia", contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: visionPrompt("torax") }).catch(() => {});
              const vp = aiPrepare([visionPrompt("torax")]);
              const todo = bodies.join("|").toLowerCase();
              return bodies.length === 1 && !!vp && vp.ok && !vp.blocked && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
            } finally {
              fichas = sF; activeFichaId = sA; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.2: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) impide el fetch", () => {
            const realFetch = window.fetch, bodies = [], bloq = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              ["Familiar al 55 00 00 00 00, Rx tórax", "12345678901234"].forEach((t) => {
                const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
                callAiBridge({ prompt: t }).catch(() => {});
              });
              return bodies.length === 0 && bloq.every(Boolean);
            } finally {
              window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.2: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
            const sv = RAC, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              RAC = null;
              const a = aiPrepare(["TC tórax"]); callAiBridge({ prompt: "TC tórax" }).catch(() => {});
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, stripForAi: sv.pii.stripForAi } };
              const b = aiPrepare(["TC tórax"]); callAiBridge({ prompt: "TC tórax" }).catch(() => {});
              const toastB = $("toast").textContent;
              return a === null && b === null && toastB === RA_CORE_MSG && bodies.length === 0 &&
                Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }]'''

rrep('''          }]
        ];
        let ok = 0; const fails = [];''',
     '''          }],
''' + RADIO_TESTS + '''
        ];
        let ok = 0; const fails = [];''')
rd.save()

rsw = Doc("apps/radio/sw.js")
rsw.rep("Radio Assist v1.1", "Radio Assist v1.2")
rsw.rep('const CACHE_NAME = "radio-assist-v1.1";', 'const CACHE_NAME = "radio-assist-v1.2";')
rsw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
rsw.save()


# ============================================================ Hub (index.html), README, CLAUDE, Docs y e2e_ra.cjs
h = Doc("index.html")
h.rep('appName: "Cx Assist",\n          version: "v1.6",', 'appName: "Cx Assist",\n          version: "v1.7",')
h.rep('"ERAS · ATLS", "44 pruebas"', '"ERAS · ATLS", "48 pruebas"')
h.rep('appName: "GyO Assist",\n          version: "v1.5",', 'appName: "GyO Assist",\n          version: "v1.6",')
h.rep('"Candado 3T", "45 pruebas"', '"Candado 3T", "49 pruebas"')
h.rep('appName: "MI Assist",\n          version: "v1.5",', 'appName: "MI Assist",\n          version: "v1.6",')
h.rep('"CAD / Insulina", "47 pruebas"', '"CAD / Insulina", "51 pruebas"')
h.rep('appName: "Pedi Assist",\n          version: "v1.5",', 'appName: "Pedi Assist",\n          version: "v1.6",')
h.rep('"Crup / Asma", "49 pruebas"', '"Crup / Asma", "53 pruebas"')
h.rep('appName: "ORL Assist",\n          version: "v1.1",', 'appName: "ORL Assist",\n          version: "v1.2",')
h.rep('"Bell · House-Brackmann", "63 pruebas"', '"Bell · House-Brackmann", "67 pruebas"')
h.rep('appName: "Oftalmo Assist",\n          version: "v1.1",', 'appName: "Oftalmo Assist",\n          version: "v1.2",')
h.rep('"Ojo rojo", "61 pruebas"', '"Ojo rojo", "65 pruebas"')
h.rep('appName: "Radio Assist",\n          version: "v1.1",', 'appName: "Radio Assist",\n          version: "v1.2",')
h.rep('"Contraste · Premedicación", "49 pruebas"', '"Contraste · Premedicación", "52 pruebas"')
h.save()

rm = Doc("README.md")
rm.rep("cx/    Cx Assist v1.6    (44 pruebas)", "cx/    Cx Assist v1.7    (48 pruebas)")
rm.rep("gyo/   GyO Assist v1.5   (45 pruebas)", "gyo/   GyO Assist v1.6   (49 pruebas)")
rm.rep("mi/    MI Assist v1.5    (47 pruebas)", "mi/    MI Assist v1.6    (51 pruebas)")
rm.rep("pedi/  Pedi Assist v1.5  (49 pruebas)", "pedi/  Pedi Assist v1.6  (53 pruebas)")
rm.rep("orl/   ORL Assist v1.1   (63 pruebas)", "orl/   ORL Assist v1.2   (67 pruebas)")
rm.rep("oftalmo/ Oftalmo Assist v1.1 (61 pruebas)", "oftalmo/ Oftalmo Assist v1.2 (65 pruebas)")
rm.rep("radio/ Radio Assist v1.1 (49 pruebas)", "radio/ Radio Assist v1.2 (52 pruebas)")
rm.save()

cl = Doc("CLAUDE.md")
cl.rep("| gyo | GyO Assist | v1.5 | 45 |", "| gyo | GyO Assist | v1.6 | 49 |")
cl.rep("| mi | MI Assist | v1.5 | 47 |", "| mi | MI Assist | v1.6 | 51 |")
cl.rep("| pedi | Pedi Assist | v1.5 | 49 |", "| pedi | Pedi Assist | v1.6 | 53 |")
cl.rep("| cx | Cx Assist | v1.6 | 44 |", "| cx | Cx Assist | v1.7 | 48 |")
cl.rep("| orl | ORL Assist | v1.1 | 63 |", "| orl | ORL Assist | v1.2 | 67 |")
cl.rep("| oftalmo | Oftalmo Assist | v1.1 | 61 |", "| oftalmo | Oftalmo Assist | v1.2 | 65 |")
cl.rep("| radio | Radio Assist | v1.1 | 49 |", "| radio | Radio Assist | v1.2 | 52 |")
cl.save()

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.5 (45 pruebas, núcleo RACore 1.0 y modo seguro offline)",
       "v1.6 (49 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("v1.5 (47 pruebas, núcleo RACore 1.0 y modo seguro offline)",
       "v1.6 (51 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("v1.5 (49 pruebas, núcleo RACore 1.0 y modo seguro offline)",
       "v1.6 (53 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("v1.6 (44 pruebas, núcleo RACore 1.0 y modo seguro offline)",
       "v1.7 (48 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("v1.1 (63 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG",
       "v1.2 (67 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), derivada de MG")
pl.rep("v1.1 (61 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG",
       "v1.2 (65 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), derivada de MG")
pl.rep("v1.1 (49 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG",
       "v1.2 (52 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1), derivada de MG")
pl.rep("Cx 44/44 (v1.6, RACore 1.0), GyO 45/45 (v1.5, RACore 1.0), MI 47/47 (v1.5, RACore 1.0), Pedi 49/49 (v1.5, RACore 1.0), ORL 63/63 (v1.1, RACore 1.0), Oftalmo 61/61 (v1.1, RACore 1.0), Radio 49/49 (v1.1, RACore 1.0)",
       "Cx 48/48 (v1.7, RACore 1.1), GyO 49/49 (v1.6, RACore 1.1), MI 51/51 (v1.6, RACore 1.1), Pedi 53/53 (v1.6, RACore 1.1), ORL 67/67 (v1.2, RACore 1.1), Oftalmo 65/65 (v1.2, RACore 1.1), Radio 52/52 (v1.2, RACore 1.1)")
pl.save()

pn = Doc("docs/PLAN-NUCLEO.md")
pn.rep("- **Después:** anonimizado estricto común, en una versión aparte con auditor clínico. `herramientas/hc/ra-hc-core.js` pasa a `core/ra-hc-1.0.0.js` cuando lo use una segunda app.",
       "- ~~**Fase 6a (Plantilla A):**~~ hecha (4 dic 2026): MG v1.5.4, Cx v1.7, GyO v1.6, MI v1.6, Pedi v1.6, ORL v1.2, Oftalmo v1.2 y Radio v1.2 usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada). Siguiente: **Fase 6b** en Psiq, Urg, Geri y Anest. `herramientas/hc/ra-hc-core.js` pasa a `core/ra-hc-1.0.0.js` cuando lo use una segunda app.")
pn.save()

e2e = Doc("pruebas/e2e_ra.cjs")
e2e.rep("['orl', 'orl-assist-v1.1', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.1', /Oftalmo Assist/], ['radio', 'radio-assist-v1.1', /Radio Assist/]",
        "['orl', 'orl-assist-v1.2', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.2', /Oftalmo Assist/], ['radio', 'radio-assist-v1.2', /Radio Assist/]")
e2e.rep("""  const extraA = [
    ['cx', 'cx-assist-v1.6', /Cx Assist/],
    ['gyo', 'gyo-assist-v1.5', /GyO Assist/],
    ['mi', 'mi-assist-v1.5', /MI Assist/],
    ['pedi', 'pedi-assist-v1.5', /Pedi Assist/],
    ['orl', 'orl-assist-v1.1', /ORL Assist/],
    ['oftalmo', 'oftalmo-assist-v1.1', /Oftalmo Assist/],
    ['radio', 'radio-assist-v1.1', /Radio Assist/]
  ];""", """  const extraA = [
    ['cx', 'cx-assist-v1.7', /Cx Assist/],
    ['gyo', 'gyo-assist-v1.6', /GyO Assist/],
    ['mi', 'mi-assist-v1.6', /MI Assist/],
    ['pedi', 'pedi-assist-v1.6', /Pedi Assist/],
    ['orl', 'orl-assist-v1.2', /ORL Assist/],
    ['oftalmo', 'oftalmo-assist-v1.2', /Oftalmo Assist/],
    ['radio', 'radio-assist-v1.2', /Radio Assist/]
  ];""")
e2e.rep("try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.0.js'); } catch (_) { return false; }\n    }, cache);\n    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.0.js', hasCoreCache);",
        "try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.1.js'); } catch (_) { return false; }\n    }, cache);\n    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.1.js', hasCoreCache);")
e2e.save()

print("Fase 6a (Plantilla A con RACore 1.1) aplicada en cx, gyo, mi, pedi, orl, oftalmo y radio.")
