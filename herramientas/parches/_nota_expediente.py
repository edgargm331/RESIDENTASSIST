# -*- coding: utf-8 -*-
"""Helper compartido para el puente «Enviar al Expediente (Recetario)» en apps Plantilla A."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol

BTN_HTML = (
    '            <button type="button" class="btn btn-secondary" id="btn-nota-print"><svg class="ic gold"><use href="#i-printer"/></svg>Imprimir / PDF</button>\n'
    '          </div>\n'
    '          <div class="btn-row no-print" style="margin-top:8px">\n'
    '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n'
    '          </div>'
)

ANCHOR_BTN = (
    '            <button type="button" class="btn btn-secondary" id="btn-nota-print"><svg class="ic gold"><use href="#i-printer"/></svg>Imprimir / PDF</button>\n'
    '          </div>'
)

JS_TMPL = r"""      const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
      function raBuildNotaInboxPayload() {
        const f = getActiveFicha();
        const v = (id) => ($(id) ? String($(id).value || "").trim() : "");
        const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
        const rawDx = v("nota-dx") || (f && f.dx ? String(f.dx).trim() : "");
        const mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
        const diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
        const cie10 = mCie ? mCie[1] : "";
        const bodyRaw = v("nota-output") || v("nota-input");
        const subjetivo = $("nota-expand-jerga") && $("nota-expand-jerga").checked && bodyRaw === v("nota-input")
          ? expandGlossary(bodyRaw) : bodyRaw;
        const plan = __PLAN_EXPR__;
        const exploracion = __EXPL_EXPR__;
        if (!diagnostico && !subjetivo && !plan) return null;
        const tMap = { "Evolución": "Evolución", "Urgencias": "Urgencias", "Procedimiento": "Procedimiento" };
        const tipo = tMap[activeNotaTipo] || "Consulta externa";
        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        return {
          formato: "ra-nota-borrador",
          version: "1.0.0",
          id: "nb_" + Array.from(rb, (b) => b.toString(36).padStart(2, "0")).join("").slice(0, 10),
          creado: new Date(now).toISOString(),
          expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "__APP_KEY__", nombre: "__APP_NAME__", version: APP_META.version },
          paciente: {
            nombre: f ? String(f.nombre || "").trim() : "",
            edad: __EDAD_EXPR__,
            sexo: __SEXO_EXPR__,
            pesoKg: pos(f && f.peso),
            tallaCm: pos(f && f.talla)
          },
          nota: {
            tipo,
            motivo: "",
            subjetivo,
            exploracion,
            diagnostico,
            cie10,
            plan,
            pronostico: v("nota-pron"),
            signos: {
              ta: v("nv-ta"), fc: v("nv-fc"), fr: v("nv-fr"), temp: v("nv-temp"),
              sat: v("nv-spo2"), glu: v("nv-glu"),
              peso: __PESO_EXPR__, talla: __TALLA_EXPR__
            }
          }
        };
      }
      function raSendNotaToExpediente() {
        const b = raBuildNotaInboxPayload();
        if (!b) { showToast("Escribe al menos la evolución, diagnóstico o plan antes de enviar."); return; }
        const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
        let h = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
        h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(lo eliges en el Recetario)") +
          li("Tipo de nota", N.tipo) +
          li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
        if (N.subjetivo) h += '<div class="mini-label">Resumen</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
        $("receta-envio-body").innerHTML = h;
        const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
        const prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
        if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente';
        if (send) send.textContent = "Enviar al Expediente";
        const done = () => {
          m.classList.remove("open");
          if (ttl && prevTtl) ttl.innerHTML = prevTtl;
          if (send && prevSend) send.textContent = prevSend;
          send.onclick = null; cancel.onclick = null; x.onclick = null;
        };
        send.onclick = () => {
          try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }
          catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
          done();
          location.href = "../receta/#importar-nota";
        };
        cancel.onclick = done; x.onclick = done;
        m.classList.add("open");
      }
      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
"""

TESTS_TMPL = r"""          ["v__VN__ Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            const sF = fichas, sA = activeFichaId, sItems = rxState.items;
            try {
              dxEl.value = "Padecimiento de prueba (Z00.0)";
              inEl.value = "Evolución clínica estable sin datos de alarma";
              taEl.value = "118/76"; fcEl.value = "74";
              const b = raBuildNotaInboxPayload();
              dxEl.value = ""; inEl.value = ""; $("nota-output").value = ""; activeFichaId = null; rxState.items = [];
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "__APP_KEY__" && b.nota.diagnostico === "Padecimiento de prueba" &&
                b.nota.cie10 === "Z00.0" && b.nota.signos.ta === "118/76" && b.nota.signos.fc === "74" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v__VN__ Expediente: raSendNotaToExpediente abre #modal-receta-envio sin escribir sessionStorage hasta confirmar", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input");
            const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              dxEl.value = "Diagnóstico de control (Z01.9)";
              inEl.value = "Sin complicaciones";
              raSendNotaToExpediente();
              const isOpen = $("modal-receta-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-receta-envio-cancel").click();
              const closed = !$("modal-receta-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              dxEl.value = pDx; inEl.value = pIn;
              if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
            }
          }],
"""


def patch_plantilla_a_nota(
    app: str,
    name: str,
    vo: str,
    vn: str,
    po: int,
    pn: int,
    extra_pairs=None,
    plan_expr='rxState.items.length ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join("; ") : ""',
    edad_expr="pos(f && f.edad)",
    sexo_expr='f && (f.sexo === "F" || f.sexo === "M") ? f.sexo : ""',
    expl_expr='""',
    peso_expr='f && f.peso ? String(f.peso) : ""',
    talla_expr='f && f.talla ? String(f.talla) : ""',
):
    html_p = os.path.join(ROOT, "apps", app, "index.html")
    sw_p = os.path.join(ROOT, "apps", app, "sw.js")

    raw_h = rd(html_p)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print(f"{app} ya tiene #btn-nota-expediente")
        return

    h = rep(h, 'version: "' + vo + '"', 'version: "' + vn + '"')
    h = rep(h, f"Autodiagnóstico determinístico ({po} pruebas)", f"Autodiagnóstico determinístico ({pn} pruebas)")
    h = rep(h, f"Ejecutar pruebas ({po})", f"Ejecutar pruebas ({pn})")
    for a, b in (extra_pairs or []):
        h = rep(h, a, b)

    h = rep(h, ANCHOR_BTN, BTN_HTML)

    js = (
        JS_TMPL.replace("__APP_KEY__", app)
        .replace("__APP_NAME__", name)
        .replace("__PLAN_EXPR__", plan_expr)
        .replace("__EXPL_EXPR__", expl_expr)
        .replace("__EDAD_EXPR__", edad_expr)
        .replace("__SEXO_EXPR__", sexo_expr)
        .replace("__PESO_EXPR__", peso_expr)
        .replace("__TALLA_EXPR__", talla_expr)
    )
    h = rep(
        h,
        '      $("btn-receta-recetario").addEventListener("click", raSendToRecetario);\n',
        '      $("btn-receta-recetario").addEventListener("click", raSendToRecetario);\n' + js,
    )

    tests_js = TESTS_TMPL.replace("__VN__", vn).replace("__APP_KEY__", app)
    h = rep(
        h,
        '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n',
        '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + tests_js,
    )
    wr(html_p, eol(raw_h, h))

    raw_w = rd(sw_p)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, f"{name} v{vo}", f"{name} v{vn}")
    w = rep(w, f'const CACHE_NAME = "{app}-assist-v{vo}";', f'const CACHE_NAME = "{app}-assist-v{vn}";')
    wr(sw_p, eol(raw_w, w))
    print(f"OK {app} v{vn} ({pn} pruebas)")
